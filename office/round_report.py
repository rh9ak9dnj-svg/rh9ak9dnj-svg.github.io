#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""회차 결과 — 12:00·18:30 검수가 '10명 중 몇 명 시작/완료/미이행, 지시별 done/blocked/무응답'을 표로 낸다.

  python3 office/round_report.py                 # 표로 출력
  python3 office/round_report.py --write         # office/report/R-{회차}.json 로 저장
  python3 office/round_report.py --baseline      # 신규 구조 도입 전 기준선(legacy 카드 기준)

세는 방법
 · 시작 = beat.at 이 이번 회차 시작 이후
 · 완료 = beat 가 있고, 내 인박스 지시가 전부 ack(done/blocked)
 · 미이행 = 시작은 했는데 인박스 지시가 남음
 · 무응답 = beat 없음
 · 지시별: done / blocked / 무응답(ack 없음)
산출물 도착 = delivered 가 있거나 당일 커밋(작성자 이름) 이 있는 사람
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
OFFICE = os.path.dirname(os.path.abspath(__file__))
IDS = ["doking1", "doking2", "doking3", "doking4",
       "keyring1", "keyring2", "keyring3", "keyring4", "vooy1", "vooy2"]
NAME = {"doking1": "도킹1", "doking2": "도킹2", "doking3": "도킹3", "doking4": "도킹4",
        "keyring1": "키링1", "keyring2": "키링2", "keyring3": "키링3", "keyring4": "키링4",
        "vooy1": "브이1", "vooy2": "브이2"}


def p(*parts):
    return os.path.join(OFFICE, *parts)


def jload(path, default=None):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def parse_at(s):
    if not isinstance(s, str) or not s.strip():
        return None
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S", "%m-%d %H:%M"):
        try:
            dt = datetime.strptime(s.strip(), fmt)
            return dt.replace(tzinfo=KST) if dt.tzinfo is None else dt
        except ValueError:
            continue
    return None


def today_commits():
    """오늘 커밋의 작성자별 건수(있으면) — 산출물 도착 판정에 쓴다.

    1차: 작성자 이름·noreply 주소로 귀속.
    2차: 1차에서 못 붙은 커밋(예: 저장소 소유 계정으로 올라온 키링2 커밋)은
         제목 앞머리(`keyring2:`·`키링2:`)로 귀속한다 — 12-10 실측에서 키링2가
         개인 주소로 9건을 올려 '커밋 0'으로 잘못 집계됐다.
    """
    out = {}
    try:
        log = subprocess.run(["git", "log", "--since=midnight", "--format=%an|%ae|%s"],
                             cwd=os.path.dirname(OFFICE), capture_output=True, text=True, timeout=15).stdout
    except Exception:
        return out
    rest = []
    for line in log.splitlines():
        parts = line.split("|", 2)
        if len(parts) < 2:
            continue
        an, ae = parts[0], parts[1]
        subj = parts[2] if len(parts) > 2 else ""
        hit = None
        for aid, name in NAME.items():
            if an.strip() == name or ae.strip().startswith(aid + "@"):
                hit = aid
                break
        if hit:
            out[hit] = out.get(hit, 0) + 1
        else:
            rest.append(subj.strip())
    for subj in rest:
        for aid, name in NAME.items():
            # 12-12: `keyring2: …`·`키링2: …` 만 보던 탓에 `키링2 12-12 10:45 회차 — …`
            # (이름 + 공백) 형식 7건이 또 '커밋 0'으로 잡혔다. 이름 뒤에 오는 구분자
            # (:·공백···—)까지 인정한다. 이름이 다른 낱말의 앞부분인 경우는 막는다.
            for head in (aid + ":", name + ":", name + " ", name + "·", name + "—", name + "-"):
                if subj.startswith(head):
                    out[aid] = out.get(aid, 0) + 1
                    break
            else:
                continue
            break
    return out


def main():
    rnd = jload(p("round.json"), {}) or {}
    start = parse_at(rnd.get("start")) or datetime.now(KST).replace(hour=0, minute=0, second=0, microsecond=0)
    commits = today_commits()
    rows = []
    item_stats = {}
    for aid in IDS:
        card = jload(p("agents", aid + ".json"), {}) or {}
        inbox = jload(p("inbox", aid + ".json"), {}) or {}
        beat = card.get("beat") or {}
        beat_at = parse_at(beat.get("at"))
        ack_block = card.get("ack") or {}
        # 12-13 결함 수정: ack 는 '회차'에 딸린 기록이다. 이전 회차의 ack 를 그대로 쓰면
        # 인박스 지시 ID 가 우연히 같을 때(A-90·Q-01 등 매 회차 반복) 지난 회차의 done 이
        # 이번 회차 완료로 둔갑한다 — 12-13 09:27 실측에서 도킹1이 beat 12-12 13:00·
        # ack.round R-2026-12-11-1600 인데도 '완료 1/1/0'으로 집계됐다.
        # 그래서 ack.round 가 이번 회차와 같을 때만 지시 완료로 센다.
        ack = (ack_block.get("items") or {}) if ack_block.get("round") == (rnd.get("id") or "") else {}
        items = [i for i in (inbox.get("items") or []) if isinstance(i, dict)]
        # 시작 판정: 회차가 10:00 에 열려도 08:10·09:22 처럼 먼저 처리하는 사람이 있다.
        # beat 가 이번 회차 ID 를 달고 있으면 시작으로 본다(시작 0/10·완료 2/10 모순 방지).
        started = bool((beat.get("round") == (rnd.get("id") or "") and beat_at) or (beat_at and beat_at >= start))
        done_n = sum(1 for i in items if ack.get(i.get("id")) == "done")
        blocked_n = sum(1 for i in items if ack.get(i.get("id")) == "blocked")
        open_n = len(items) - done_n - blocked_n
        if not started:
            # started 가 거짓이면 beat 가 이전 회차 것이거나 아예 없다 → 이번 회차 무응답.
            state = "무응답"
        elif items and open_n == 0:
            state = "완료"
        else:
            state = "미이행"
        delivered = len(card.get("delivered") or [])
        rows.append({
            "id": aid, "name": NAME[aid], "state": state, "started": started,
            "beat": beat.get("at") or "", "auth": beat.get("auth") or "",
            "authRound": beat.get("round") or "",
            "items": len(items), "done": done_n, "blocked": blocked_n, "open": open_n,
            "requests": len(card.get("requests") or []), "delivered": delivered,
            "commits": commits.get(aid, 0),
            # 읽음 판정 — .state 는 실행 환경마다 따로라(gitignore) 검수자에게 오지 않는다.
            # 그래서 카드에 커밋되는 ack.round 도 함께 본다(12-10: 9/10이 '안읽음'으로 잘못 잡혔다).
            "inboxRead": (os.path.exists(p(".state", "round-%s.json" % aid))
                          or ack_block.get("round") == (rnd.get("id") or "")),
        })
        for i in items:
            k = i.get("id")
            d = item_stats.setdefault(k, {"title": (i.get("title") or "")[:50], "done": 0, "blocked": 0, "none": 0})
            v = ack.get(k)
            d["done" if v == "done" else "blocked" if v == "blocked" else "none"] += 1

    n_start = sum(1 for r in rows if r["started"])
    n_done = sum(1 for r in rows if r["state"] == "완료")
    n_none = sum(1 for r in rows if r["state"] == "무응답")
    n_part = sum(1 for r in rows if r["state"] == "미이행")

    print("┌ 회차 %s · %s" % (rnd.get("id") or "-", rnd.get("label") or ""))
    print("│ 시작 %s · 마감 %s" % (rnd.get("start") or "-", rnd.get("due") or "-"))
    print("│ 시작 %d/10 · 완료 %d/10 · 미이행 %d · 무응답 %d" % (n_start, n_done, n_part, n_none))
    print("├ %-9s %-6s %-6s %-10s %s" % ("이름", "상태", "인박스", "beat", "지시(done/blocked/남음) · 요청 · 커밋"))
    for r in rows:
        print("│ %-9s %-6s %-6s %-10s %d/%d/%d · %d · %d%s" % (
            r["name"], r["state"], "읽음" if r["inboxRead"] else "안읽음",
            (r["beat"][11:16] if r["beat"] else "-"), r["done"], r["blocked"], r["open"],
            r["requests"], r["commits"], "  auth=" + r["auth"] if r["auth"] not in ("", "unknown") else ""))
    if item_stats:
        print("├ 지시별")
        for k, v in item_stats.items():
            print("│ %-6s done %d · blocked %d · 무응답 %d  %s" % (k, v["done"], v["blocked"], v["none"], v["title"]))
    stale = [r["name"] for r in rows if not r["beat"]]
    print("└ 미응답: %s" % (", ".join(stale) if stale else "없음"))

    if "--write" in sys.argv or "--baseline" in sys.argv:
        base = "--baseline" in sys.argv
        rid = ("baseline-" + datetime.now(KST).strftime("%Y-%m-%d")) if base else (
            rnd.get("id") or datetime.now(KST).strftime("R-%Y-%m-%d-%H%M"))
        out = {"schema": 1, "kind": "baseline" if base else "round-report", "round": rnd.get("id") or "",
               "note": ("신규 구조 도입 직전 기준선 — 10명 모두 beat·ack 가 없어 무응답으로 잡히는 것이 정상이다. "
                        "12-10 10:00 첫 회차부터 이 표가 실제 시작/완료를 센다." if base else ""),
               "at": datetime.now(KST).strftime("%Y-%m-%dT%H:%M:%S+09:00"),
               "summary": {"started": n_start, "done": n_done, "partial": n_part, "noresponse": n_none, "total": 10},
               "rows": rows, "items": item_stats}
        path = p("report", rid + ".json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("기록: office/report/%s.json (%dB)" % (rid, os.path.getsize(path)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
