#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""대표님 결정 한 줄 추가 — 파일을 고치는 게 아니라 decisions/{id}.jsonl 에 append 한다.

  python3 office/decide.py --agent keyring4 --target rq-keyring4-pa08 \
      --decision 확정 --note "1호 가격 $45" --evidence commit:90c5a8a

화면의 '결재 대기'는 requests − decisions 로 계산되므로, 결정을 넣으면 그 건은 저절로 빠지고
이력은 지워지지 않는다(12-09 결재 18건 중 10건이 끝난 건이던 문제의 해법).
도킹1만 실행한다(다른 팀은 자기 requests 로 올리고 결정은 도킹1이 기록).
"""
import json
import os
import sys
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
OFFICE = os.path.dirname(os.path.abspath(__file__))
IDS = ["doking1", "doking2", "doking3", "doking4",
       "keyring1", "keyring2", "keyring3", "keyring4", "vooy1", "vooy2"]


def main():
    argv = sys.argv[1:]
    if "--help" in argv or not argv:
        print(__doc__)
        return 0
    opt = {"agent": "", "target": "", "decision": "확정", "note": "", "by": "대표님", "evidence": []}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a.startswith("--") and i + 1 < len(argv):
            k = a[2:]
            v = argv[i + 1]
            if k == "evidence":
                opt["evidence"].append(v)
            elif k in opt:
                opt[k] = v
            i += 2
            continue
        i += 1
    if opt["agent"] not in IDS:
        print("✗ --agent 는 %s 중 하나" % ", ".join(IDS), file=sys.stderr)
        return 2
    if not opt["target"]:
        print("✗ --target (요청 id 또는 legacy:...) 가 필요합니다", file=sys.stderr)
        return 2

    path = os.path.join(OFFICE, "decisions", opt["agent"] + ".jsonl")
    n = 0
    try:
        with open(path, "r", encoding="utf-8") as f:
            n = sum(1 for line in f if line.strip())
    except Exception:
        pass
    rec = {
        "id": "d-%s-%03d" % (datetime.now(KST).strftime("%m%d"), n + 1),
        "target": opt["target"],
        "decision": opt["decision"],
        "by": opt["by"],
        "at": datetime.now(KST).strftime("%Y-%m-%dT%H:%M:%S+09:00"),
        "note": opt["note"][:200],
        "evidence": opt["evidence"],
    }
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("✓ 결정 기록 — office/decisions/%s.jsonl  %s" % (opt["agent"], rec["id"]))
    print("  화면의 '결재 대기'에서 %s 가 빠집니다." % opt["target"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
