#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""마감(dDay) 저장값을 오늘 날짜 기준으로 다시 계산한다.

  python3 office/sync_dday.py           # 무엇이 바뀌는지 미리보기
  python3 office/sync_dday.py --write   # data.json 에 반영

왜 필요한가
 · 화면(index.html)은 date 로 D-Day 를 다시 계산하지만, JSON 을 읽는 사람·에이전트는
   적힌 dDay 를 그대로 믿는다. 12-13 09:27 check_data.py 실측에서 두 파일 23건이
   최대 나흘 어긋나 있었다(12-06 마감이 'D+3' → 실제 'D+7').
 · 12-07·12-11 점검 때도 같은 어긋남이 나왔다. 손으로 고치는 방식이라 다시 틀린다.
   그래서 날짜에서 계산하는 이 스크립트를 두고, 점검 회차마다 --write 로 맞춘다.
"""
import json
import os
import sys
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
OFFICE = os.path.dirname(os.path.abspath(__file__))
FILES = ["data.json"]   # 12-14: keyring-data.json 은 6명 정리 뒤 기록물이라 대상에서 뻐다.


def parse_day(value):
    s = str(value or "").strip()
    if not s:
        return None
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(s, fmt)
        except ValueError:
            continue
        return dt.replace(tzinfo=KST) if dt.tzinfo is None else dt
    return None


def wanted(date_value, today):
    d = parse_day(date_value)
    if d is None:
        return None
    days = (d.date() - today).days
    return "D-DAY" if days == 0 else ("D-%d" % days if days > 0 else "D+%d" % -days)


def main():
    write = "--write" in sys.argv
    today = datetime.now(KST).date()
    changed_total = 0
    for name in FILES:
        path = os.path.join(OFFICE, name)
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        rows = data.get("deadlines")
        if not isinstance(rows, list):
            continue
        changed = []
        for i, row in enumerate(rows):
            if not isinstance(row, dict):
                continue
            want = wanted(row.get("date"), today)
            if want is None:
                continue
            have = str(row.get("dDay", "")).strip()
            if have != want:
                changed.append((i, row.get("title", "?"), have, want))
                row["dDay"] = want
        changed_total += len(changed)
        print("%s: %d건 갱신 대상" % (name, len(changed)))
        for i, title, have, want in changed:
            print("  [%d] %-40s %s → %s" % (i, str(title)[:40], have or "(없음)", want))
        if write and changed:
            # 지난 마감이 계속 목록을 채우지 않도록, 지난 날짜 줄은 건드리지 않고 dDay 만 맞춘다.
            # (삭제·보관은 사람이 판단한다 — 기록을 지우는 일은 이 스크립트가 하지 않는다.)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=1)
                f.write("\n")
    if not write:
        print("\n미리보기만 했습니다. 반영하려면 --write")
    else:
        print("\n%d건 반영 완료 (%s 기준)" % (changed_total, today.isoformat()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
