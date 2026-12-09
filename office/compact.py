#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""컴팩션 — 상한을 넘은 기록을 archive/{월}.json 으로 옮긴다(지우지 않는다).

  python3 office/compact.py --dry     # 무엇이 얼마나 옮겨질지
  python3 office/compact.py           # 실행

대상
 · agents/{id}.json : current 8 · completed 12 · requests 8 · improve 3 · delivered 20
 · data.json / keyring-data.json : 끝난 결재·오래된 검수·성과 칩(legacy 동결 파일, 3일 뒤 폐기)
 · board/review*.json : 최근 12건
도킹1이 12:00·18:30 에 돌린다.
"""
import glob
import json
import os
import sys
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
OFFICE = os.path.dirname(os.path.abspath(__file__))
DRY = "--dry" in sys.argv
CAPS = {"current": 8, "completed": 12, "requests": 8, "improve": 3, "delivered": 20}


def p(*parts):
    return os.path.join(OFFICE, *parts)


def jload(path, default=None):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def jdump(path, obj):
    if DRY:
        return
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def main():
    arch_path = p("archive", datetime.now(KST).strftime("%Y-%m") + ".json")
    arch = jload(arch_path, None) or {"schema": 1, "month": datetime.now(KST).strftime("%Y-%m"),
                                      "note": "상한을 넘은 기록 보관 — 화면은 읽지 않는다.", "agents": {}}
    moved = 0
    for path in sorted(glob.glob(p("agents", "*.json"))):
        a = jload(path, None)
        if not isinstance(a, dict):
            continue
        aid = a.get("id") or os.path.basename(path)[:-5]
        cut_any = False
        for k, cap in CAPS.items():
            v = a.get(k)
            if isinstance(v, list) and len(v) > cap:
                extra = v[cap:]
                arch.setdefault("agents", {}).setdefault(aid, {}).setdefault(k, []).extend(extra)
                a[k] = v[:cap]
                moved += len(extra)
                cut_any = True
                print("  %-10s %-10s %d → %d" % (aid, k, len(v), cap))
        if cut_any:
            jdump(path, a)

    for name in ("board/review.json", "board/review-keyring.json"):
        path = p(name)
        b = jload(path, None)
        if not isinstance(b, dict):
            continue
        items = b.get("items") or []
        if len(items) > 12:
            arch.setdefault("board", {}).setdefault(name, []).extend(items[12:])
            b["items"] = items[:12]
            moved += len(items) - 12
            print("  %-22s %d → 12" % (name, len(items)))
            jdump(path, b)

    if moved:
        jdump(arch_path, arch)
        print("✓ %d건을 office/archive/%s 로 옮겼습니다%s" % (
            moved, os.path.basename(arch_path), " (dry — 쓰지 않음)" if DRY else ""))
    else:
        print("✓ 상한을 넘은 파일이 없습니다.")
    for path in (p("data.json"), p("keyring-data.json")):
        if os.path.exists(path):
            n = os.path.getsize(path)
            print("  %s %.0fKB%s" % (os.path.basename(path), n / 1024, "  ← 150KB 초과" if n > 150 * 1024 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
