#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""전체 검사 — 경고만 낸다. 누구의 push 도 막지 않는다(12-08 F-4 재발 방지).

  python3 office/check_all.py           # 4명 카드 + 보드·인박스·결정 + 크기
  python3 office/check_all.py --strict  # 경고가 있으면 exit 1 (도킹1 검수용, 남의 push 와 무관)

검사 항목
 · 4명(도킹1~4) 카드 존재·구조·상한·미래 시각·개인정보(check_agent 와 같은 규칙)
 · 파일 크기(80% 경고) — 192KB 상한에 다시 접근하는지
 · 인박스 지시 id 와 ack id 대조, 인박스가 가리키는 요청이 카드에 있는지
 · 보드·요약의 미래 시각, 회차 id 일치
"""
import glob
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_agent  # noqa: E402

OFFICE = os.path.dirname(os.path.abspath(__file__))
IDS = ["doking1", "doking2", "doking3", "doking4"]


def p(*parts):
    return os.path.join(OFFICE, *parts)


def jload(path, default=None):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def size_check(warns, rows):
    for path in rows:
        if not os.path.exists(path):
            continue
        n = os.path.getsize(path)
        if n > 150 * 1024:
            warns.append("%s %.0fKB — 192KB 상한의 80%%. 컴팩션 필요(office/compact.py)" % (os.path.basename(path), n / 1024))


def main():
    strict = "--strict" in sys.argv
    warns, fails = [], []

    for aid in IDS:
        path = p("agents", aid + ".json")
        if not os.path.exists(path):
            fails.append("카드 없음: office/agents/%s.json" % aid)
            continue
        f, w = check_agent.check(path)
        fails += ["%s: %s" % (aid, x) for x in f]
        warns += ["%s: %s" % (aid, x) for x in w]

    # 결정이 붙은 요청 id — 끝난 요청은 카드에서 지운다(A-96).
    # 12-18 18:30: 결정이 붙어 카드에서 정상적으로 지운 요청(rq-doking4-etsy-print·pa18)을
    # 인박스 origin 이 아직 가리킨다고 '카드에도 보고에도 없음' 경고가 났다 — 끝난 요청을
    # 지우는 A-96 을 오히려 경고로 벌한 셈이라, 결정이 있는 target 도 '아는 id' 로 본다.
    dec_target = {}
    for aid in IDS:
        try:
            with open(p("decisions", aid + ".jsonl"), "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    d = json.loads(line)
                    if d.get("target"):
                        dec_target[d["target"]] = d
        except (OSError, ValueError):
            continue

    # 인박스 ↔ ack ↔ requests
    rnd = jload(p("round.json"), {}) or {}
    # 지난 회차 보고의 지시 id — 인박스 item 의 origin 은 이번 회차 요청뿐 아니라
    # 직전 회차 지시(T-xxx)·결정(D-xx-xxx)을 가리킬 수도 있다. (12-11: D-10-003 → T-120)
    report_ids = set()
    for rp in glob.glob(p("report", "*.json")):
        obj = jload(rp, {}) or {}
        for k in (obj.get("items") or {}):
            report_ids.add(k)
    for aid in IDS:
        inbox = jload(p("inbox", aid + ".json"), {}) or {}
        card = jload(p("agents", aid + ".json"), {}) or {}
        if inbox.get("round") and rnd.get("id") and inbox.get("round") != rnd.get("id"):
            warns.append("%s: 인박스 회차(%s)가 round.json(%s)과 다름" % (aid, inbox.get("round"), rnd.get("id")))
        req_ids = {r.get("id") for r in (card.get("requests") or []) if isinstance(r, dict)}
        known = req_ids | report_ids | set(dec_target)
        for it in inbox.get("items") or []:
            o = it.get("origin")
            if o and o not in known:
                warns.append("%s: 인박스 %s 가 가리키는 요청 %s 가 카드에도 지난 보고에도 없음" % (aid, it.get("id"), o))
        ack_obj = card.get("ack") or {}
        ack = ack_obj.get("items") or {}
        # ack 는 자기 회차의 기록이다 — 회차가 넘어가면 지난 회차 ack 가 남는 것이 정상이라
        # (round_report.py 와 같은 규칙) 회차가 같을 때만 인박스와 대조한다.
        ack_round = str(ack_obj.get("round") or "").strip()
        if ack_round and ack_round != str(inbox.get("round") or "").strip():
            continue
        ids = {i.get("id") for i in (inbox.get("items") or [])}
        for k in ack:
            if k not in ids:
                warns.append("%s: ack '%s' 가 인박스에 없음" % (aid, k))

    # 요청 id 재사용·잔존 (12-17 신설, A-96)
    #   도킹4가 12-14에 결정이 붙은 rq-doking4-pa20 을 오늘 새 결재(A+ 밴드 v3)에 다시 써서,
    #   그 결재가 대시보드에서 '이미 닫힌 것'으로 보였다(publish_round 는 결정이 붙은 id 를 건너뛴다).
    #   id 는 한 번만 쓴다 — 새 결재는 카드의 다음 번호로 올린다.
    seen_req = {}
    for aid in IDS:
        card = jload(p("agents", aid + ".json"), {}) or {}
        for r in (card.get("requests") or []):
            rid = (r or {}).get("id") if isinstance(r, dict) else None
            if not rid:
                continue
            if rid in seen_req:
                warns.append("요청 id 중복: %s 가 %s·%s 두 카드에 있음" % (rid, seen_req[rid], aid))
            seen_req[rid] = aid
            if rid in dec_target:
                warns.append("%s: 요청 id '%s' 에 이미 결정(%s)이 붙어 있음 — 끝난 요청은 카드에서 지우고, 새 결재에는 다시 쓰지 않는다(A-96: 그대로 두면 결재 목록에서 닫힌 것으로 보인다)" % (
                    aid, rid, dec_target[rid].get("id") or "-"))

    # 계속 이월된 지시 (12-18 신설, A-97)
    #   T-261 은 12-17 12:00 → 17:00 → 12-18 06:30 으로 마감만 옮기며 세 번 넘어왔고 결국 미이행이었다.
    #   마감만 미루는 자동 이월은 '아무도 결정하지 않는 일'을 만든다 — 24시간 이상 넘어온 지시는
    #   검수가 대표님 결정(폐기·직접 처리)으로 올린다.
    def _round_at(s):
        s = (s or "").strip()
        if not s.startswith("R-"):
            return None
        s = s[2:].replace("-1000", "T10:00:00+09:00").replace("-1600", "T16:00:00+09:00")
        return check_agent.parse_at(s)

    for aid in IDS:
        inbox = jload(p("inbox", aid + ".json"), {}) or {}
        cur = _round_at(inbox.get("round"))
        for it in (inbox.get("items") or []):
            cf = it.get("carriedFrom") or ""
            if not cf or cf == inbox.get("round"):
                continue
            cf_at = _round_at(cf)
            if cur and cf_at and (cur - cf_at) >= check_agent.timedelta(hours=24):
                warns.append("%s: 지시 '%s' 가 %s 이후 계속 이월 — 24시간 넘긴 지시는 마감만 미루지 말고 대표님 결정(폐기/직접 처리)으로 올린다(A-97)" % (
                    aid, it.get("id"), cf))

    # 보드·요약·회차의 미래 시각 (키링 전용 보드는 12-14 archive 로 옮겼다)
    now = check_agent.datetime.now(check_agent.KST)
    for name in ("summary.json", "round.json", "board/deadlines.json", "board/review.json",
                 "board/revenue.json"):
        obj = jload(p(name), None)
        if obj is None:
            continue
        for path, s in check_agent._walk_strings(obj):
            if path.endswith((".updatedAt", ".at", ".asOf")) and isinstance(s, str):
                dt = check_agent.parse_at(s)
                if dt and dt > now + check_agent.timedelta(minutes=30):
                    warns.append("%s%s 가 미래 시각: %s" % (name, path, s))

    # 문서 사본(data.json)이 개인 카드보다 오래됐는지
    # 12-10 R-1: 화면이 이 사본만 읽어 12-09에 멈췄다. 카드가 더 새로우면 사본 합치기가 빠진 것이다.
    # 12-14: keyring-data.json 은 6명 정리 뒤 기록물(현행 인원 아님)이 되어 검사 대상에서 뺐다.
    for for_dept, ids, dfile in (("pickle", ["doking1", "doking2", "doking3", "doking4"], "data.json"),):
        doc = jload(p(dfile), {}) or {}
        doc_at = (doc.get("meta") or {}).get("updatedAt") or ""
        ddt = check_agent.parse_at(doc_at) if doc_at else None
        if not ddt:
            continue
        newest, newest_id = None, ""
        for aid in ids:
            card = jload(p("agents", aid + ".json"), {}) or {}
            at = (card.get("beat") or {}).get("at") or ""
            cdt = check_agent.parse_at(at) if at else None
            if cdt and (newest is None or cdt > newest):
                newest, newest_id = cdt, aid
        if newest and (newest - ddt) > check_agent.timedelta(hours=12):
            hours = int((newest - ddt).total_seconds() // 3600)
            warns.append("%s 가 개인 카드(%s)보다 %d시간 오래됨 — 사본 합치기 누락(R-1)" % (dfile, newest_id, hours))

    # check_data.py 의 '검사 실패' 를 경고로 끌어온다.
    # 12-12: check_all 은 '실패 0'인데 check_data 는 6건 실패였다 — 개인정보 검사가
    # 이 화면에 안 떠서 12:00·18:30 검수에서 놓친다(공개 저장소에 개인 메일).
    # 경고 전용 원칙은 그대로다 — push 는 막지 않는다.
    try:
        out = subprocess.run([sys.executable, p("check_data.py")], cwd=OFFICE,
                             capture_output=True, text=True, timeout=120).stdout
        if "검사 실패:" in out:
            tail = out.split("검사 실패:", 1)[1]
            for line in tail.splitlines():
                line = line.strip()
                if line.startswith("- "):
                    warns.append("check_data " + line[2:])
    except Exception as e:  # 검사기 자체가 깨져도 이 검사는 계속 돈다
        warns.append("check_data 를 돌리지 못함: %s" % e)

    # 크기
    rows = [p("summary.json"), p("round.json"), p("data.json"), p("keyring-data.json")]
    rows += glob.glob(p("board", "*.json")) + glob.glob(p("agents", "*.json"))
    size_check(warns, rows)
    total = sum(os.path.getsize(x) for x in glob.glob(p("agents", "*.json")))
    if total > 120 * 1024:
        warns.append("agents 합계 %.0fKB — 60KB 권장 초과" % (total / 1024))

    print("== 전체 검사 ==")
    print("  카드 %d/%d · 실패 %d · 경고 %d · agents 합계 %.0fKB" % (
        len(glob.glob(p("agents", "*.json"))), len(IDS), len(fails), len(warns), total / 1024))
    for x in fails:
        print("  ✗ " + x)
    for x in warns[:40]:
        print("  경고 · " + x)
    if len(warns) > 40:
        print("  경고 … %d건 더" % (len(warns) - 40))
    print("  ※ 이 검사는 아무의 push 도 막지 않습니다(경고 전용). 커밋 전 검사는 check_agent.py 가 합니다.")
    if strict and (fails or warns):
        return 1
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
