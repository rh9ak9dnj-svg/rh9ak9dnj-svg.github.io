#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""D0 시드 — 동결 전 data.json·keyring-data.json 에서 새 구조 파일을 만든다.

※ 2026-12-14 이후에는 실행하지 않는다. 키링 1~4·브이 1~2 6명을 정리해 4인 체제가 됐고,
   이 시드는 keyring-data.json(빈 기록물)에서 멤버를 읽으므로 빈 카드만 만든다. 기록 보관용.

  office/agents/{id}.json          10명 각자 카드 (그 사람만 쓴다)
  office/board/{deadlines,revenue,review}[-keyring].json   도킹1 단독
  office/summary.json              전광판·오늘 값 (도킹1 단독)
  office/round.json                회차 브리핑 (도킹1 단독)
  office/inbox/{id}.json           지시 1건 = 1항목 (도킹1 단독이 쓰고, 각자 읽는다)
  office/decisions/{id}.jsonl      대표님 결정 append-only (도킹1 단독)
  office/registry/{id}.json        서비스 담당·상태 (각자 자기 것만)
  office/registry/services.json    위 10개를 합친 읽기용 사본 (도킹1 생성)
  office/archive/2026-12.json      넘친 기록 보관
  office/data.json, keyring-data.json  컴팩션(동결 전 정리)

원본은 지우지 않는다. 넘친 항목은 archive 로 옮기고, 원본 파일 자체는 git 이력·브랜치에 남는다.
이미 있는 agents/*.json 은 --force 없이는 건드리지 않는다(운영 중 기록 보호).

사용:  python3 office/tools/seed_agents.py [--force] [--dry]
"""
import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # office/
KST = timezone(timedelta(hours=9))
NOW = datetime.now(KST)

FORCE = "--force" in sys.argv
DRY = "--dry" in sys.argv

ID_MAP = {"d1": "doking1", "d2": "doking2", "d3": "doking3", "d4": "doking4",
          "k1": "keyring1", "k2": "keyring2", "k3": "keyring3", "k4": "keyring4",
          "vooy1": "vooy1", "vooy2": "vooy2"}
DEPT_OF = {"doking1": "pickle", "doking2": "pickle", "doking3": "pickle", "doking4": "pickle",
           "keyring1": "keyring", "keyring2": "keyring", "keyring3": "keyring", "keyring4": "keyring",
           "vooy1": "keyring", "vooy2": "keyring"}
OWNER_TO_ID = {"도킹1": "doking1", "도킹2": "doking2", "도킹3": "doking3", "도킹4": "doking4",
               "키링1": "keyring1", "키링2": "keyring2", "키링3": "keyring3", "키링4": "keyring4",
               "브이1": "vooy1", "브이2": "vooy2"}
ALL_IDS = list(DEPT_OF.keys())

UI_KEYS = ("short", "color", "colorDark", "sprite", "desk", "hotspot", "badge", "bub", "tag", "pos",
           "areas", "connections")


def p(*parts):
    return os.path.join(ROOT, *parts)


def read(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write(path, obj, indent=1):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = json.dumps(obj, ensure_ascii=False, indent=indent) + "\n"
    if DRY:
        print("  [dry] %s %dB" % (os.path.relpath(path, ROOT), len(text.encode())))
        return len(text.encode())
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text.encode())


def cut(s, n):
    s = "" if s is None else str(s)
    return s if len(s) <= n else s[: n - 1] + "…"


def write_jsonl(path, rows):
    """append-only 한 줄 1레코드(JSONL). 빈 파일도 만든다(경로 고정)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    if DRY:
        print("  [dry] %s %dB (%d줄)" % (os.path.relpath(path, ROOT), len(text.encode()), len(rows)))
        return len(text.encode())
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text.encode())


def split_completed(line):
    """ '12-09 10:41 제목 — 설명' → {at, title, note} """
    s = "" if line is None else str(line).strip()
    m = re.match(r"^(\d{2}-\d{2})\s+(\d{1,2}:\d{2})\s+(.*)$", s)
    if not m:
        m2 = re.match(r"^(\d{2}-\d{2})\s+(.*)$", s)
        if m2:
            return {"at": m2.group(1), "title": cut(m2.group(2), 120)}
        return {"at": "", "title": cut(s, 120)}
    body = m.group(3)
    head, _, rest = body.partition(" — ")
    if not rest:
        head, _, rest = body.partition(" —") if " —" in body else (body, "", "")
    return {"at": m.group(1) + " " + m.group(2), "title": cut(head, 120),
            "note": cut(rest or (body if not rest else ""), 240)}


def pending_filter(pa):
    """이미 끝난 결재를 걸러 낸다 — 12-09 실측에서 18건 중 10건이 끝난 건이었다."""
    st = str(pa.get("status") or "")
    ti = str(pa.get("title") or "")
    if re.match(r"^\s*\[(완료|확정|결정|확인 완료|게시 완료)\]", ti):
        return False
    if re.match(r"^\s*(완료|종결|확정)\b", st) or "완료 —" in st or st.startswith("완료"):
        return False
    return True


def decided_filter(pa):
    """대표님 확정으로 기록된 건 — decisions 로 옮긴다.
    판단 근거는 원문 그대로다: 상태 문장에 '대표님' 또는 '확정'이 있거나, 제목이 [확정]/[결정]으로 시작.
    옮길 때 note 에 원문을 그대로 적어 추적할 수 있게 한다."""
    st = str(pa.get("status") or "")
    ti = str(pa.get("title") or "")
    return ("대표님" in st) or ("확정" in st) or bool(re.match(r"^\s*\[(확정|결정)\]", ti))


def main():
    src_p = read(p("data.json"))
    src_k = read(p("keyring-data.json"))
    if not DRY and "compactedAt" in (src_p.get("meta") or {}) and "--allow-compacted" not in sys.argv:
        sys.exit("이미 컴팩션된 data.json 입니다. 원본을 되살린 뒤 실행하세요:\n"
                 "  git checkout origin/main -- office/data.json office/keyring-data.json")
    archive = {
        "schema": 1, "month": "2026-12", "kind": "archive",
        "note": "12-09 신규 구조 전환 때 상한을 넘은 항목을 원문 그대로 옮겨 두었다. 화면은 읽지 않고, 12:00 컴팩션 때만 채운다. 원본 파일은 브랜치 archive/legacy-2026-12-09 와 git 이력에 그대로 있다.",
        "movedAt": NOW.strftime("%Y-%m-%dT%H:%M:%S+09:00"),
        "pickle": {"highlights": [], "pendingApprovals": [], "reviewPipeline": [], "deadlines": [], "membersCompleted": {}},
        "keyring": {"highlights": [], "pendingApprovals": [], "reviewPipeline": [], "deadlines": [], "workLog": [], "membersCompleted": {}},
    }
    sizes = {}

    # ── 1. 에이전트 카드 ────────────────────────────────────────────────
    agents = {}
    for dept, src in (("pickle", src_p), ("keyring", src_k)):
        for m in src.get("members", []):
            aid = ID_MAP.get(m.get("id"))
            if not aid:
                continue
            comp = [split_completed(x) for x in (m.get("completed") or [])]
            keep = comp[:12]
            for extra in comp[12:]:
                archive[dept]["membersCompleted"].setdefault(aid, []).append(extra)
            agent = {
                "schema": 1,
                "id": aid,
                "name": m.get("name"),
                "dept": dept,
                "role": cut(m.get("role"), 90),
                "color": m.get("color"),
                "beat": {"at": "", "round": "", "auth": "unknown"},
                "ack": {"round": "", "at": "", "items": {}},
                "mood": cut(m.get("mood"), 240),
                "current": [{
                    "title": cut(t.get("title"), 100),
                    "kind": t.get("kind") or t.get("type") or "active",
                    "progress": t.get("progress"),
                    "status": cut(t.get("status"), 60),
                    "note": cut(t.get("note"), 200),
                } for t in (m.get("current") or [])[:8]],
                "completed": keep,
                "improve": [cut(x, 160) for x in (m.get("improve") or [])[:3]],
                "requests": [],
                "delivered": [],
                "ui": {k: m.get(k) for k in UI_KEYS if m.get(k) is not None},
                "seedNote": "12-09 신규 구조 시드 — 원본 data.json/%s 에서 옮겼다. 첫 회차(12-10 10:00)부터 beat·ack 를 직접 남긴다." % (
                    "data.json" if dept == "pickle" else "keyring-data.json"),
            }
            agents[aid] = agent

    # ── 2. 결재(requests)·결정(decisions) ───────────────────────────────
    decisions = {aid: [] for aid in ALL_IDS}
    n_req = 0
    for dept, src in (("pickle", src_p), ("keyring", src_k)):
        for pa in src.get("pendingApprovals") or []:
            aid = OWNER_TO_ID.get(str(pa.get("owner") or "").strip())
            if decided_filter(pa):
                if aid:
                    decisions[aid].append({
                        "id": "d-seed-" + str(pa.get("id")),
                        "target": "legacy:" + dept + ":" + str(pa.get("id")),
                        "decision": "확정",
                        "by": "대표님",
                        "at": "",
                        "recordedAt": NOW.strftime("%Y-%m-%dT%H:%M:%S+09:00"),
                        "note": cut(pa.get("title"), 100) + " — " + cut(pa.get("status"), 160),
                        "evidence": ["legacy:office/%s#%s" % (
                            "data.json" if dept == "pickle" else "keyring-data.json", pa.get("id"))],
                    })
                continue
            if not pending_filter(pa):
                archive[dept]["pendingApprovals"].append(pa)
                continue
            if not aid:
                archive[dept]["pendingApprovals"].append(pa)
                continue
            n_req += 1
            agents[aid]["requests"].append({
                "id": "rq-%s-%s" % (aid, pa.get("id")),
                "title": cut(pa.get("title"), 110),
                "ask": cut(pa.get("detail"), 300),
                "due": cut(pa.get("due"), 40),
                "urgency": pa.get("urgency") or "보통",
                "from": "legacy:%s" % pa.get("id"),
                "evidence": ["legacy:office/%s#%s" % (
                    "data.json" if dept == "pickle" else "keyring-data.json", pa.get("id"))],
            })

    for aid in ALL_IDS:
        a = agents[aid]
        for extra in a["requests"][8:]:
            archive[a["dept"]]["pendingApprovals"].append(extra)
        a["requests"] = a["requests"][:8]

    # ── 3. 보드(도킹1 단독) ────────────────────────────────────────────
    def board_deadlines(src, dept):
        rows = []
        for d in sorted((src.get("deadlines") or []), key=lambda x: str((x or {}).get("date") or "")):
            row = dict(d)
            row["detail"] = cut(row.get("detail"), 300)
            row["title"] = cut(row.get("title"), 120)
            rows.append(row)
        keep, moved = rows[:16], rows[16:]
        archive[dept]["deadlines"] = moved
        return {"schema": 1, "kind": "deadlines", "dept": dept,
                "asOf": (src.get("meta") or {}).get("updatedAt", ""),
                "note": "도킹1 단독 파일. 다른 팀은 자기 requests 로 마감 변경을 요청하고, 도킹1이 12:00·18:30 에 반영한다.",
                "items": keep}

    def board_review(src, dept):
        rows = []
        for r in src.get("reviewPipeline") or []:
            row = dict(r)
            row["title"] = cut(row.get("title"), 140)
            row["note"] = cut(row.get("note"), 260)
            rows.append(row)
        keep, moved = rows[:12], rows[12:]
        archive[dept]["reviewPipeline"] = moved
        return {"schema": 1, "kind": "review", "dept": dept,
                "asOf": (src.get("meta") or {}).get("updatedAt", ""),
                "note": "검수 파이프라인 — 최근 12건만 화면에 두고 나머지는 archive/2026-12.json.",
                "items": keep}

    def board_revenue(src, dept):
        rb = dict(src.get("revenueBoard") or {})
        return {"schema": 1, "kind": "revenue", "dept": dept, "asOf": rb.get("asOf", ""),
                "note": "채널 값은 소유자가 requests 로 제안하고 도킹1이 반영한다.",
                "summary": rb.get("summary") or {}, "domestic": rb.get("domestic") or [],
                "global": rb.get("global") or []}

    sizes["board"] = []
    for dept, src in (("pickle", src_p), ("keyring", src_k)):
        suffix = "" if dept == "pickle" else "-keyring"
        for name, fn in (("deadlines", board_deadlines), ("review", board_review), ("revenue", board_revenue)):
            sizes["board"].append(write(p("board", name + suffix + ".json"), fn(src, dept)))

    # ── 4. summary.json — 전광판·오늘 값 (도킹1 단독) ───────────────────
    def meta_of(src, dept):
        m = dict(src.get("meta") or {})
        hl = m.pop("highlights", []) or []
        keep, moved = hl[:6], hl[6:]
        archive[dept]["highlights"] = moved
        m["highlights"] = keep
        for k in ("notice", "seedNote", "todayPointsNote"):
            if m.get(k):
                m[k] = cut(m[k], 220)
        return m

    summary = {"schema": 1, "kind": "summary",
               "asOf": max((src_p.get("meta") or {}).get("updatedAt", ""), (src_k.get("meta") or {}).get("updatedAt", "")),
               "note": "도킹1 단독 파일. 3초 요약·전광판·오늘 적립 값. 다른 팀은 읽기만 한다.",
               "pickle": meta_of(src_p, "pickle"), "keyring": meta_of(src_k, "keyring"),
               "links": {"pickle": src_p.get("links") or {}, "keyring": src_k.get("links") or {}},
               "connections": {"pickle": src_p.get("connections") or {}, "keyring": src_k.get("connections") or {}},
               "securityLog": {"pickle": (src_p.get("securityLog") or [])[:6],
                               "keyring": (src_k.get("securityLog") or [])[:3]}}
    sizes["summary"] = write(p("summary.json"), summary)

    # ── 5. round.json — 다음 회차 ───────────────────────────────────────
    nxt = datetime(2026, 12, 10, 10, 0, tzinfo=KST)
    rnd = {
        "schema": 1, "kind": "round", "id": "R-2026-12-10-1000",
        "label": "12-10 10:00 회차 (신규 구조 첫 회차)",
        "start": nxt.strftime("%Y-%m-%dT%H:%M:%S+09:00"),
        "due": nxt.replace(hour=11, minute=0).strftime("%Y-%m-%dT%H:%M:%S+09:00"),
        "close": "12-10 12:00 검수에서 10명 시작/완료/미이행을 집계한다",
        "status": "준비",
        "from": "도킹1",
        "common": [
            {"id": "A-90", "title": "새 기록 방식 첫 회차",
             "body": "office/agents/{내 id}.json 하나만 쓰고, 시작할 때 round_sync.py 를 돌려 beat·ack 를 남긴다. data.json·keyring-data.json 은 동결(읽기 전용)."},
            {"id": "A-91", "title": "결재는 요청으로, 결정은 파일로",
             "body": "대표님 결재가 필요한 건은 자기 requests 에 올린다. 결정은 office/decisions/{내 id}.jsonl 에 한 줄씩 쌓이고, '결재 대기'는 requests − decisions 로 화면이 계산한다."},
            {"id": "A-92", "title": "근거 없는 '완료' 금지",
             "body": "completed·requests 에는 commit:/drive:/url: 근거를 붙인다. 12-09 검수에서 파일이 없는 '교체 완료'가 적발됐다."},
        ],
        "note": "12-09 17:45 대표님 승인으로 신규 구조를 배포했다. 이 회차부터 10명 전원이 같은 round.json 을 읽고 시작·종료를 남긴다.",
    }
    sizes["round"] = write(p("round.json"), rnd)

    # ── 6. inbox/{id}.json — 지시 1건 = 1항목 ──────────────────────────
    for aid in ALL_IDS:
        a = agents[aid]
        items = [{
            "id": "A-90", "kind": "rule",
            "title": "새 기록 방식으로 전환 — 내 파일은 office/agents/%s.json 하나" % aid,
            "body": "12-09 대표님 승인. 시작할 때 `python3 office/round_sync.py --id %s` 를 먼저 돌리고, beat·ack 를 남긴 뒤 작업한다. data.json·keyring-data.json 은 동결이라 쓰지 않는다." % aid,
            "due": "12-10 11:00", "state": "open",
            "evidence": ["commit:REL-12-09-hq-d0"],
        }]
        for i, rq in enumerate(a["requests"][:6], start=1):
            items.append({
                "id": "Q-%02d" % i, "kind": "request",
                "title": rq["title"], "body": rq["ask"][:240],
                "due": rq["due"] or "미정", "state": "open",
                "origin": rq["id"],
            })
        inbox = {"schema": 1, "id": aid, "name": a["name"], "round": rnd["id"],
                 "issuedAt": NOW.strftime("%Y-%m-%dT%H:%M:%S+09:00"), "from": "도킹1",
                 "items": items}
        sizes.setdefault("inbox", 0)
        sizes["inbox"] += write(p("inbox", aid + ".json"), inbox)
        sizes.setdefault("decisions", 0)
        sizes["decisions"] += write_jsonl(p("decisions", aid + ".jsonl"), decisions[aid])

    # ── 7. registry/{id}.json — 서비스 담당·상태(식별자 없음) ───────────
    #     'owner' 는 업무 주인일 뿐, 로그인·세션을 누가 맡는지 정하는 값이 아니다(로그인은 각자).
    services_by = {aid: [] for aid in ALL_IDS}
    def add_svc(aid, key, name, status, last, issue="", note=""):
        services_by[aid].append({"key": key, "name": name, "status": status,
                                 "owner": agents[aid]["name"], "lastCheck": last,
                                 "issue": cut(issue, 120), "note": cut(note, 160)})

    add_svc("doking1", "naver-blog", "네이버 블로그", "차단", "12-09 10:38", "nidlogin 리다이렉트(read-only 좌석)")
    add_svc("doking1", "tistory", "티스토리", "운영", "12-09 09:40", "애드센스 재심사 대기")
    add_svc("doking1", "threads", "스레드", "운영", "12-09 15:00", "")
    add_svc("doking1", "payoneer", "Payoneer", "승인", "12-09 10:15", "", "정산 게이트 해제")
    add_svc("doking2", "apify", "Apify", "비활성", "12-09 16:38", "support 문의 발송")
    add_svc("doking2", "notion", "노션 마켓", "6종 게시", "12-09 17:00", "7호 승인 대기")
    add_svc("doking2", "gumroad", "검로드", "판매 중", "12-09 17:20", "")
    add_svc("doking3", "figma", "Figma", "plugin id 발급", "12-09 16:31", "심사 제출")
    add_svc("doking3", "framer", "Framer", "게시 준비", "12-09 16:31", "심사 대기")
    add_svc("doking4", "kdp", "Amazon KDP", "4권 Live", "12-09 09:30", "Author Page URL 미발급")
    add_svc("doking4", "creative-fabrica", "Creative Fabrica", "심사 대기", "12-09 10:00", "입점 심사")
    add_svc("doking4", "ogq", "OGQ 마켓", "등록 대기", "12-08 10:14", "드래그앤드랍 전용 — PC 필요")
    add_svc("keyring1", "naver-blog", "네이버 블로그 「도킹노트」", "운영", "12-09 16:00", "12-09 대표님 재이관")
    add_svc("keyring2", "tumblbug", "텀블벅", "조사", "12-09 13:45", "")
    add_svc("keyring3", "etsy", "Etsy", "게시 준비", "12-09 11:49", "실물 컷·AI 문구")
    add_svc("keyring3", "adobe-stock", "Adobe Stock", "명의·세금 서식", "12-09 10:00", "")
    add_svc("keyring4", "polar", "Polar", "가입·인증", "12-09 11:11", "1호 $45 확정 · 게시 대기")
    add_svc("vooy1", "affiliate", "해외 어필리에이트(Awin 등)", "조사", "12-09 17:07", "")
    add_svc("vooy2", "drive", "Google Drive (후보 문서)", "쓰기 중단", "12-09 16:09", "팀장 경유 대기")

    all_svcs = []
    for aid in ALL_IDS:
        reg = {"schema": 1, "id": aid, "name": agents[aid]["name"], "asOf": NOW.strftime("%Y-%m-%dT%H:%M:%S+09:00"),
               "note": "각자 자기 서비스의 상태만 적는다. 'owner'는 업무 담당이며 로그인·세션을 누가 맡는지 정하는 값이 아니다(로그인은 각자). 아이디·비밀번호·정산 계좌는 여기 쓰지 않는다 — Drive 02_공용_계정_채널_매핑표에만.",
               "services": services_by[aid]}
        write(p("registry", aid + ".json"), reg)
        for s in services_by[aid]:
            all_svcs.append(dict(s, id=aid))
    merged = {"schema": 1, "kind": "services-merged",
              "asOf": NOW.strftime("%Y-%m-%dT%H:%M:%S+09:00"),
              "note": "registry/{id}.json 10개를 도킹1이 합친 읽기용 사본. 손으로 고치지 않는다(다음 생성 때 덮인다).",
              "services": all_svcs}
    sizes["registry"] = write(p("registry", "services.json"), merged)
    sizes["registry_ind"] = 0 if DRY else sum(os.path.getsize(p("registry", aid + ".json")) for aid in ALL_IDS)

    mailfeed = {"schema": 1, "kind": "mailfeed",
                "asOf": NOW.strftime("%Y-%m-%dT%H:%M:%S+09:00"),
                "note": "도킹1이 Gmail·네이버 메일을 대신 읽고 정산·승인·보안·반려·심사만 요약한다. 발신자 주소·제목 원문·본문·계정 식별자는 넣지 않는다.",
                "items": []}
    write(p("registry", "mailfeed.json"), mailfeed)

    # ── 8. legacy 컴팩션 ────────────────────────────────────────────────
    def compact(src, dept, keep_hl):
        out = json.loads(json.dumps(src))
        meta = out.setdefault("meta", {})
        hl = meta.get("highlights") or []
        meta["highlights"] = hl[:keep_hl]
        pa = out.get("pendingApprovals") or []
        keep_pa = [x for x in pa if not decided_filter(x) and pending_filter(x)]
        out["pendingApprovals"] = keep_pa
        rp = out.get("reviewPipeline") or []
        out["reviewPipeline"] = rp[:12]
        dl = out.get("deadlines") or []
        dl = sorted(dl, key=lambda x: str((x or {}).get("date") or ""))
        out["deadlines"] = dl[:16]
        if "workLog" in out:
            out["workLog"] = (out.get("workLog") or [])[:20]
        for m in out.get("members") or []:
            m["mood"] = cut(m.get("mood"), 400)
            m["completed"] = [cut(x, 400) for x in (m.get("completed") or [])[:8]]
            for t in m.get("current") or []:
                t["note"] = cut(t.get("note"), 400)
        meta["compactedAt"] = NOW.strftime("%Y-%m-%dT%H:%M:%S+09:00")
        meta["compactedNote"] = ("12-09 192KB 방어 컴팩션 — 이미 끝난 결재 %d건·오래된 검수 %d건·성과 칩 %d개를 archive/2026-12.json 으로 옮겼다. "
                                 "원본은 브랜치 archive/legacy-2026-12-09 와 git 이력에 있다. 이 파일은 3일 동결(읽기 전용)이다."
                                 ) % (len(pa) - len(keep_pa), len(rp) - 12, len(hl) - keep_hl)
        return out

    cp = compact(src_p, "pickle", 8)
    ck = compact(src_k, "keyring", 6)
    sizes["data.json"] = write(p("data.json"), cp)
    sizes["keyring-data.json"] = write(p("keyring-data.json"), ck)

    sizes["archive"] = write(p("archive", "2026-12.json"), archive)

    # ── 9. agents 쓰기 ─────────────────────────────────────────────────
    sizes["agents"] = {}
    for aid, a in agents.items():
        path = p("agents", aid + ".json")
        if os.path.exists(path) and not FORCE:
            print("  keep  agents/%s.json (이미 있음 — --force 로만 덮는다)" % aid)
            sizes["agents"][aid] = os.path.getsize(path)
            continue
        sizes["agents"][aid] = write(path, a)

    print("\n== 시드 결과 ==")
    tot = 0
    for k, v in sizes.items():
        if isinstance(v, dict):
            s = sum(v.values())
            tot += s
            print("  %-18s %7dB" % (k, s))
        elif isinstance(v, list):
            tot += sum(v)
            print("  %-18s %7dB" % (k, sum(v)))
        else:
            print("  %-18s %7dB" % (k, v))
    print("  신규 파일 합계 %7dB (legacy 컴팩션 결과 제외)" % tot)


if __name__ == "__main__":
    main()
