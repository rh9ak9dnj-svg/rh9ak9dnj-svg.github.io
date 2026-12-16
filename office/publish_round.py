#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""다음 회차 발행 — 도킹1이 아침(08:00)·낮(12:00)에 돌린다.

  python3 office/publish_round.py --slot 10       # 10:00 회차
  python3 office/publish_round.py --slot 16       # 16:00 회차

하는 일
 1) office/round.json 을 새 회차로 바꾼다(공통 안건 포함)
 2) 4명 inbox 를 다시 만든다 — 내 카드의 열린 requests(결정이 붙지 않은 것) + 새 규칙 + 지난 회차 미이행
 3) 인박스가 바뀌므로 각자의 round_sync 확인 기록은 자동으로 무효가 된다(그게 목적이다)

2026-12-14: 키링 1~4·브이 1~2 6명 정리 → 도킹 1·2·3·4 4명에게만 인박스를 발행한다.
"""
import json
import os
import sys
from datetime import datetime, timedelta, timezone

KST = timezone(timedelta(hours=9))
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


def jdump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def decisions_of(aid):
    out = []
    try:
        with open(p("decisions", aid + ".jsonl"), "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    out.append(json.loads(line))
    except Exception:
        pass
    return out


def main():
    slot = "10"
    for i, a in enumerate(sys.argv):
        if a == "--slot" and i + 1 < len(sys.argv):
            slot = sys.argv[i + 1]
    now = datetime.now(KST)
    hh = 10 if slot == "10" else 16
    start = now.replace(hour=hh, minute=0, second=0, microsecond=0)
    if start < now - timedelta(hours=1):
        start = start + timedelta(days=1)
    rid = start.strftime("R-%Y-%m-%d-%H%M")
    prev = jload(p("round.json"), {}) or {}

    # ② 이미 발행된 회차 id 는 다시 쓰지 않는다(12-16 T-253).
    #    같은 id 를 다시 발행하면 인박스가 새로 쓰이면서 각자의 확인 기록이 무효가 되고,
    #    그 회차에 이미 답한 사람이 '무응답'으로 다시 잡힌다.
    if prev.get("id") == rid:
        print("✗ %s 는 이미 발행된 회차입니다 — 다시 쓰지 않습니다(다음 슬롯으로 미루세요)." % rid, file=sys.stderr)
        return 3

    rnd = {
        "schema": 1, "kind": "round", "id": rid,
        "label": "%s 회차" % start.strftime("%m-%d %H:%M"),
        "start": start.strftime("%Y-%m-%dT%H:%M:%S+09:00"),
        "due": (start + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%S+09:00"),
        "close": "다음 검수에서 4명 시작/완료/미이행을 집계한다",
        "status": "진행", "from": "도킹1",
        "common": [
            {"id": "A-90", "title": "회차 시작은 round_sync.py 한 줄",
             "body": "`python3 office/round_sync.py --id {내 id}` 로 인박스를 확인하고 beat·ack 를 남긴다. 이 기록이 없으면 push 가 거절된다."},
            {"id": "A-91", "title": "결재는 requests, 결정은 decisions",
             "body": "대표님 결재가 필요한 건만 내 카드 requests 에 올린다(최대 8건). 결정은 도킹1이 decisions/{id}.jsonl 에 남긴다."},
            {"id": "A-92", "title": "근거 없는 '완료' 금지",
             "body": "completed·requests 에는 commit:/drive:/url: 근거를 붙인다."},
        ],
        "note": "이전 회차 %s → %s." % (prev.get("id") or "-", rid),
    }
    # ① common 은 덮어쓰지 않고 id 로 병합한다(12-16 T-253).
    #    이전에 손으로 넣은 규칙(A-93 등)이 발행할 때마다 사라지던 문제.
    _ids = {c.get("id") for c in rnd["common"]}
    _kept = []
    for c in (prev.get("common") or []):
        cid = c.get("id")
        if cid and cid not in _ids:
            rnd["common"].append(c)
            _ids.add(cid)
            _kept.append(cid)
    if _kept:
        print("· 이전 공통 규칙 유지: %s" % ", ".join(_kept))
    jdump(p("round.json"), rnd)

    made = 0
    for aid in IDS:
        card = jload(p("agents", aid + ".json"), {}) or {}
        dec = {d.get("target") for d in decisions_of(aid)}
        items = [{
            "id": "A-90", "kind": "rule",
            "title": "회차 시작 확인 — office/agents/%s.json" % aid,
            "body": "round_sync.py 로 인박스를 확인하고 beat·ack 를 남긴 뒤 작업한다.",
            "due": rnd["due"][11:16], "state": "open",
        }]
        n = 0
        for r in card.get("requests") or []:
            if r.get("id") in dec:
                continue
            n += 1
            items.append({"id": "Q-%02d" % n, "kind": "request",
                          "title": r.get("title") or "", "body": (r.get("ask") or "")[:240],
                          "due": r.get("due") or "미정", "state": "open", "origin": r.get("id")})
        for d in decisions_of(aid):
            if d.get("at", "") and d.get("at", "") >= (prev.get("start") or ""):
                items.append({"id": "D-%s" % (d.get("id") or "")[-6:], "kind": "decision",
                              "title": "%s 결정: " % (d.get("by") or "대표님") + (d.get("decision") or ""),
                              "body": (d.get("note") or "")[:200], "due": "확인", "state": "open",
                              "origin": d.get("target")})
        # ③ 이전 인박스의 수동 T-* 중 state=open 을 승계한다(12-16 T-253).
        #    규칙·결재는 다시 만들지만 손으로 쓴 작업 지시는 여기서만 살아남는다.
        #    카드 ack 에 done 이라고 적힌 건은 승계하지 않는다(끝난 일을 다시 시키지 않는다).
        prev_inbox = jload(p("inbox", aid + ".json"), {}) or {}
        ack = card.get("ack") or {}
        ack_items = ack.get("items") or {}
        ack_same = ack.get("round") == prev_inbox.get("round")
        have = {i.get("id") for i in items}
        carried = []
        for it in (prev_inbox.get("items") or []):
            iid = it.get("id") or ""
            if not iid.startswith("T-") or iid in have:
                continue
            if it.get("state") != "open":
                continue
            if ack_same and ack_items.get(iid) == "done":
                continue
            body = it.get("body") or ""
            if it.get("carriedFrom"):
                body = "[이월 %s] " % it["carriedFrom"] + body
            # 이월 항목의 옛 마감이 이미 지났으면 새 회차 마감으로 바꾸고 원 마감을 남긴다.
            due = it.get("due") or rnd["due"][11:16]
            if due[:5] < rnd["due"][5:10] and due[:2].isdigit() and due[2:3] == "-":
                body = "[원 마감 %s] " % due + body
                due = rnd["due"][11:16]
            items.append({"id": iid, "kind": it.get("kind") or "task", "title": it.get("title") or "",
                          "body": body, "due": due, "state": "open",
                          "carriedFrom": it.get("carriedFrom") or prev_inbox.get("round")})
            have.add(iid)
            carried.append(iid)
        if carried:
            print("· %s 이월 작업: %s" % (aid, ", ".join(carried)))
        jdump(p("inbox", aid + ".json"), {
            "schema": 1, "id": aid, "name": card.get("name") or aid, "round": rid,
            "issuedAt": now.strftime("%Y-%m-%dT%H:%M:%S+09:00"), "from": "도킹1",
            "items": items,
        })
        made += 1
    print("✓ %s 발행 — inbox %d개 다시 씀 (이전 확인 기록은 무효)" % (rid, made))
    return 0


if __name__ == "__main__":
    sys.exit(main())
