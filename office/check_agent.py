#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""내 카드 한 개만 검사한다 — 남의 파일 오류로 내 push 가 막히지 않게.

  python3 office/check_agent.py office/agents/doking3.json

실패(exit 1)는 구조가 깨져 화면이 못 읽는 경우만이다.
상한 초과·미래 시각·개인정보 패턴은 실패(커밋 차단), 문장 길이·근거 누락은 경고.
전체 검사는 도킹1이 12:00·18:30 에 check_all.py 로 한다.
(2026-12-14부터 검사 대상은 도킹 1~4 4명이다. 키링·브이 카드는 office/archive/키링브이-2026-12-14/ 에 기록으로 남아 있다.)
"""
import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
CAPS = {"current": 8, "completed": 12, "requests": 8, "improve": 3, "delivered": 20}
NOTE_MAX = 240
OFFICE = os.path.dirname(os.path.abspath(__file__))

PII = [
    ("이메일", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("전화번호", re.compile(r"\b01[016789][- ]?\d{3,4}[- ]?\d{4}\b")),
    ("계좌·카드 형태", re.compile(r"\b\d{4}[- ]\d{4}[- ]\d{4}[- ]\d{4}\b")),
]
RRN = re.compile(r"\b(\d{6})[- ]?(\d{7})\b")
SAFE_CTX = ("ISBN", "ASIN", "plugin", "plugin_id", "B0H", "B0N", "해시", "sha", "md5", "바이트", "B ")


def _rrn_hits(s):
    """주민등록번호 형태만 잡는다 — ISBN 9798149633012 같은 13자리 ISBN·plugin id 는 개인정보가 아니다.
    앞 6자리가 실제 날짜(YYMMDD)로 읽히고, 가까이 ISBN/ASIN/plugin 같은 표지가 없을 때만 의심한다."""
    out = []
    for m in RRN.finditer(s):
        mm, dd = int(m.group(1)[2:4]), int(m.group(1)[4:6])
        if not (1 <= mm <= 12 and 1 <= dd <= 31):
            continue
        ctx = s[max(0, m.start() - 30):m.end() + 5]
        if any(k in ctx for k in SAFE_CTX):
            continue
        out.append(m.group(0))
    return out


def _walk_strings(obj, path="$"):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from _walk_strings(v, path + "." + str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _walk_strings(v, "%s[%d]" % (path, i))


YEARLESS_ROLLBACK = timedelta(days=180)  # 연도 없는 MM-DD 가 올해로 읽어 이보다 미래면 작년 기록


def _parse_yearless(s, fmt, now):
    """연도 없는 'MM-DD [HH:MM]' → 올해로 읽되, 6개월 넘게 미래면 작년 기록으로 본다.

    2027-01-01 연도 경계: '12-31 18:50' 을 올해(2027)로 읽으면 2026년 기록이
    '미래 시각'으로 차단됐다. 6개월 안쪽의 미래는 올해로 그대로 두어 미래 시각 차단
    (10분 초과)은 계속 동작한다. 연도가 있는 YYYY-MM-DD 형식에는 쓰지 않는다.
    """
    try:
        dt = datetime.strptime(s, fmt)
    except ValueError:
        return None
    try:
        cur = dt.replace(year=now.year, tzinfo=KST)
    except ValueError:  # 02-29 처럼 올해에 없는 날짜
        cur = None
    if cur is not None and cur <= now + YEARLESS_ROLLBACK:
        return cur
    try:
        return dt.replace(year=now.year - 1, tzinfo=KST)
    except ValueError:
        return cur


def parse_at(s):
    """'12-09 11:11' / ISO 문자열 → aware datetime (KST). 실패하면 None."""
    if not isinstance(s, str) or not s.strip():
        return None
    s = s.strip()
    now = datetime.now(KST)
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S", "%m-%d %H:%M", "%Y-%m-%d %H:%M", "%m-%d"):
        if fmt.startswith("%m-%d"):
            dt = _parse_yearless(s, fmt, now)
        else:
            try:
                dt = datetime.strptime(s, fmt)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=KST)
            except ValueError:
                dt = None
        if dt is not None:
            return dt
    return None


def check(path):
    fails, warns = [], []
    try:
        with open(path, "r", encoding="utf-8") as f:
            a = json.load(f)
    except Exception as e:
        return ["JSON 을 읽을 수 없음: %s" % e], []
    if not isinstance(a, dict):
        return ["최상위가 객체가 아님"], []

    for k in ("schema", "id", "name", "beat", "ack"):
        if k not in a:
            fails.append("필수 키 없음: %s" % k)
    if not re.match(r"^doking[1-4]$", str(a.get("id") or "")):
        fails.append("id 형식 오류: %s (doking1~4 — 12-14부터 키링·브이 6명은 정리됨)" % a.get("id"))
    if str(a.get("schema")) != "1":
        fails.append("schema 는 1 이어야 함")

    for k, cap in CAPS.items():
        v = a.get(k)
        if isinstance(v, list) and len(v) > cap:
            fails.append("%s 상한 초과: %d건 (최대 %d) — 오래된 것부터 archive 로 옮기세요" % (k, len(v), cap))

    now = datetime.now(KST)
    beat_at = (a.get("beat") or {}).get("at") or ""
    if not beat_at:
        warns.append("beat.at 없음 — 회차 시작 때 round_sync.py 로 기록하세요")
    else:
        dt = parse_at(beat_at)
        if dt is None:
            fails.append("beat.at 형식 오류: %s" % beat_at)
        elif dt > now + timedelta(minutes=10):
            fails.append("beat.at 이 미래: %s" % beat_at)
    for i, c in enumerate(a.get("completed") or []):
        at = c.get("at") if isinstance(c, dict) else ""
        if at:
            dt = parse_at(at)
            if dt and dt > now + timedelta(minutes=10):
                fails.append("completed[%d].at 이 미래: %s" % (i, at))
    for i, t in enumerate(a.get("current") or []):
        note = (t or {}).get("note") or ""
        if len(note) > NOTE_MAX:
            warns.append("current[%d].note %d자 (권장 %d자 이하)" % (i, len(note), NOTE_MAX))
    for i, r in enumerate(a.get("requests") or []):
        if not (r.get("evidence") or []):
            warns.append("requests[%d] '%s' 근거 없음 — commit:/drive:/url: 중 하나" % (i, str(r.get("title"))[:30]))
        for ev in r.get("evidence") or []:
            if not re.match(r"^(commit|drive|url|legacy|data):", str(ev)):
                warns.append("requests[%d] 근거 형식: %s" % (i, ev))

    for p, s in _walk_strings(a):
        for label, rx in PII:
            if rx.search(s):
                fails.append("개인정보 의심(%s) %s" % (label, p))
        if _rrn_hits(s):
            fails.append("개인정보 의심(주민등록번호 형태) %s" % p)

    # 남의 지시를 ack 하지 않았는지(내 인박스에 없는 id)
    inbox = os.path.join(OFFICE, "inbox", str(a.get("id")) + ".json")
    if os.path.exists(inbox):
        try:
            with open(inbox, "r", encoding="utf-8") as f:
                ib = json.load(f)
            ids = {i.get("id") for i in (ib.get("items") or []) if isinstance(i, dict)}
            ack = a.get("ack") or {}
            # ack 는 이름 붙은 회차의 기록이다. 회차가 넘어가면 지난 회차 ack 가 남아 있는 것이
            # 정상이므로(round_report.py 와 같은 규칙), 회차가 같을 때만 인박스와 대조한다.
            ack_round = str(ack.get("round") or "").strip()
            same_round = (not ack_round) or (ack_round == str(ib.get("round") or "").strip())
            if same_round:
                for k2 in (ack.get("items") or {}):
                    if k2 not in ids:
                        warns.append("ack.items 의 '%s' 가 내 인박스에 없음" % k2)
        except Exception:
            pass
    return fails, warns


def main():
    paths = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not paths:
        print("사용: python3 office/check_agent.py office/agents/{내 id}.json")
        return 2
    bad = 0
    for p in paths:
        fails, warns = check(p)
        name = os.path.basename(p)
        if fails:
            bad += 1
            print("✗ %s — 커밋 불가 %d건" % (name, len(fails)))
            for f in fails:
                print("   · " + f)
        else:
            print("✓ %s" % name)
        for w in warns[:8]:
            print("   경고 · " + w)
        if len(warns) > 8:
            print("   경고 … %d건 더" % (len(warns) - 8))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
