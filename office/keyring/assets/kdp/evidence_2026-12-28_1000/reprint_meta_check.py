#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KDP 새 판(개정판) 재출간 메타데이터 검사기 (2026-12-25 신설 · T-348 ② 후속)

무엇을 재는가
  `KDP_3호_A안_새판_재출간_체크리스트_2026-12-25.md`(12-25 12:30)와
  `KDP_L3_상위8권_제목문법_및_개정안_2026-12-25.md` §6 의 3호·7호 개정안(A/B)을
  사람이 눈으로 세지 않고 숫자로 검사한다.

  후보 1건마다:
   C1  제목+부제 합계(KDP 자동 콜론 1자) ≤ 200자 · 199자 권장 여유
   C2  PDF 메타데이터 제목(T + ": " + S) ≤ 200자 — spec.KDP_TITLE 과 같은 문자열
   C3  제목 유지 여부 ↔ 앞표지 무변경 표시(front_cover_changed) 정합
   C4  앞표지 무변경이면 실물 cover.pdf md5 = 라이브 표지 md5, barcode_zone clean
   C5  `Previously published as {제목} by {작가}.` — 설명 필드 맨 첫 줄과 정확 일치
   C6  Edition number 정수 ≥ 2
   C7  시리즈 번호 = 현행 권 번호(Book #1/#3) 유지
   C8  금지 문구 0 (타사 브랜드·순위·광고 표현)
   C9  사실 정합 — Skill Levels 수·Pages/Cards 수·Ages·단면(One-Sided) 표기
   C10 키워드 7칸 · 각 ≤ 50자 · 중복 0 · 단면 아닌 책의 one-sided 금지 ·
       자매 책 라이브 키워드와 같은 문구 0
   C10b(참고 WARN) 키워드가 제목·부제 단어 밖의 새 검색 축을 갖는가 —
       모든 낱말이 제목·부제에 이미 있으면 새 검색 축 0으로 WARN(12-27 추가)
   C11 ISBN — D+1 발급 예약(placeholder) 또는 새 ISBN-13(체크섬·979-8·기존 번호와 다름)

  그리고 현행 라이브 5권의 제목·부제 자수와 키워드 7칸도 같은 규칙으로 점검해
  `현행 라이브 점검` 표에 ⚠ 로 남긴다(종료코드에 영향 없음).

쓰는 법
  python3 kdp-project/tools/reprint_meta_check.py                    # 기본 후보 4건
  python3 kdp-project/tools/reprint_meta_check.py --only k3-A
  python3 kdp-project/tools/reprint_meta_check.py --candidates-file <json>
  python3 kdp-project/tools/reprint_meta_check.py --json out.json --md out.md

종료코드
  0  후보 전부 통과(위반 0)
  2  위반 있음(어느 후보의 어느 항목이 왜 틀렸는지 출력)
  1  사용법 오류 · 파일 없음
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # kdp-project/
DEFAULT_CANDIDATES = os.path.join(ROOT, "configs", "reprint_candidates_2026-12-25.json")
WORKSPACE = os.path.dirname(ROOT)

ONE_SIDED = ("one-sided", "one sided", "single-sided", "single sided")
ONE_SIDED_RE = re.compile(r"one[ -]sided|single[ -]sided", re.I)
PLACEHOLDER_PREFIX = "ASSIGN_AT_D1"
AGE_RE = re.compile(r"\bages?\s+(\d+)\s*[-–]\s*(\d+)\b", re.I)


def md5(path: str) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def path_of(rel: str) -> str:
    """후보 JSON 경로는 작업공간 루트 기준(`kdp-project/...`)."""
    if os.path.isabs(rel) or os.path.exists(rel):
        return rel
    for base in (WORKSPACE, ROOT):
        p = os.path.join(base, rel)
        if os.path.exists(p):
            return p
    return rel


def isbn13_ok(code: str) -> bool:
    digits = [c for c in code if c.isdigit()]
    if len(digits) != 13:
        return False
    total = sum((1 if i % 2 == 0 else 3) * int(d) for i, d in enumerate(digits[:12]))
    return (10 - total % 10) % 10 == int(digits[12])


def digits_of(code: str) -> str:
    return "".join(c for c in (code or "") if c.isdigit())


def keyword_issues(book: dict, keywords: list[str], all_books: dict, self_id: str):
    """키워드 규칙 위반 목록. (severity, msg) 튜플 리스트."""
    out = []
    if len(keywords) != 7:
        out.append(("FAIL", f"키워드 {len(keywords)}칸 (7칸이어야 함)"))
    if len(set(k.lower() for k in keywords)) != len(keywords):
        out.append(("FAIL", "키워드 중복"))
    for k in keywords:
        if len(k) > 50:
            out.append(("FAIL", f"키워드 50자 초과: `{k}` ({len(k)}자)"))
        if not k.strip() or k != k.strip():
            out.append(("FAIL", f"키워드 앞뒤 공백/빈칸: `{k}`"))
    if book.get("single_sided") is False:
        bad = [k for k in keywords if ONE_SIDED_RE.search(k)]
        if bad:
            out.append(("FAIL", f"단면이 아닌 책(카드 앞뒤 인쇄)에 one-sided 키워드: {bad}"))
    own_title = (book.get("title_live") or "").lower()
    for k in keywords:
        if k.lower() == own_title:
            out.append(("WARN", f"키워드가 제목과 완전히 같음: `{k}`"))
        for sibling, sb in all_books.items():
            if sibling == self_id:
                continue
            live = sb.get("keywords_live") or []
            if any(k.lower() == x.lower() for x in live):
                out.append(("FAIL", f"자매 책 {sb.get('label', sibling)} 라이브 키워드와 같은 문구: `{k}`"))
    return out


STOP_TOKENS = {"for", "and", "the", "a", "an", "to", "of", "in", "on", "with", "x"}


def _kw_tokens(text: str) -> set:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP_TOKENS}


def covered_keywords(title: str, subtitle: str, keywords: list[str]) -> list[str]:
    """키워드의 모든 낱말이 제목·부제에 이미 들어 있어 새 검색 축이 0인 칸을 찾는다."""
    have = _kw_tokens(title + " " + subtitle)
    return [k for k in keywords if _kw_tokens(k) and _kw_tokens(k) <= have]


def k_any(items, rx):
    return any(rx.search(s) for s in items)


def word_hits(text: str, words: list[str]) -> list[str]:
    """낱말 경계로만 금지 문구를 찾는다 — `screen free` 의 free 같은 부분 일치를 막는다.

    `screen free`(화면 없는 활동)는 KDP 광고 표현 `free`가 아니라서 허용한다.
    """
    low = text.lower().replace("screen free", "screen_locked").replace("screen-free", "screen_locked")
    hits = []
    for w in words:
        if re.search(r"(?<![a-z0-9])" + re.escape(w.lower()) + r"(?![a-z0-9])", low):
            hits.append(w)
    return hits


def fact_issues(book: dict, title: str, subtitle: str, keywords: list[str]):
    """사실 정합 — 숫자·연령·단면 표기. (severity, msg)."""
    out = []
    text = (title + " " + subtitle)
    low = text.lower()
    levels = book.get("levels")
    if levels:
        m = re.search(r"(\d+)\s+skill\s+levels", text, re.I)
        if m and int(m.group(1)) != levels:
            out.append(("FAIL", f"Skill Levels 수 {m.group(1)} ≠ 실제 {levels}"))
    acts = book.get("activities")
    if acts:
        for pat, label in ((r"(\d+)\s+(?:One-Sided\s+)?(?:Cutting\s+Practice\s+)?Pages", "Pages"),
                           (r"(\d+)\s+Cut-Out\s+Maze\s+Cards", "Cards"),
                           (r"(\d+)\s+Cut-and-Paste\s+Picture\s+Scenes", "Scenes")):
            for m in re.finditer(pat, text, re.I):
                if int(m.group(1)) != acts:
                    out.append(("FAIL", f"{label} 수 {m.group(1)} ≠ 실제 활동 {acts}"))
    age = book.get("age")
    if age:
        m = AGE_RE.search(title)
        if m and f"{m.group(1)}-{m.group(2)}" != age:
            out.append(("FAIL", f"제목 연령 Ages {m.group(1)}-{m.group(2)} ≠ 실제 {age}"))
    one = bool(ONE_SIDED_RE.search(text)) or k_any(keywords, ONE_SIDED_RE)
    if book.get("single_sided") is False:
        if one:
            out.append(("FAIL", "카드 앞뒤 인쇄(단면 아님)인 책에 one-sided 표기"))
    elif book.get("single_sided") is True:
        if not one:
            out.append(("WARN", "단면 인쇄 책인데 제목·부제·키워드에 one-sided 표기 없음"))
    return out


def check_candidate(c: dict, books: dict, forbidden: list[str]):
    book = books[c["book"]]
    checks = []

    def add(code, name, ok, detail, severity="FAIL"):
        checks.append({"code": code, "check": name, "ok": bool(ok),
                       "severity": severity if not ok else "PASS", "detail": detail})

    t, s = c["title"], c["subtitle"]
    rule = len(t) + len(s) + 1                     # KDP auto colon (1)
    pdf = len(t) + 2 + len(s)                      # what our PDF title carries (": ")
    add("C1", "제목+부제 ≤ 200 (KDP 콜론 1자)", rule <= 200,
        f"{len(t)}+{len(s)}+1 = {rule}자 (여유 {200 - rule}자)" +
        ("" if rule <= 199 else " · 199자 권장 초과"))
    add("C1w", "199자 권장 여유", rule <= 199,
        f"{rule}자 ≤ 199", severity="WARN")
    add("C2", "PDF 제목(T+\": \"+S) ≤ 200", pdf <= 200,
        f"{len(t)}+2+{len(s)} = {pdf}자 (여유 {200 - pdf}자)")

    same_title = (t == book["title_live"])
    add("C3", "제목 유지 ↔ 앞표지 무변경 표시", same_title == (not c.get("front_cover_changed", False)),
        "제목 동일·앞표지 무변경" if same_title and not c.get("front_cover_changed")
        else ("제목 변경·표지 재제작 표시" if (not same_title) and c.get("front_cover_changed")
              else ("제목이 바뀌었는데 front_cover_changed=false — 표지 재제작 필요" if not same_title
                    else "제목이 같은데 front_cover_changed=true")))

    if not c.get("front_cover_changed"):
        cover = path_of(book.get("cover_pdf", ""))
        exists = os.path.isfile(cover)
        real_md5 = md5(cover) if exists else None
        add("C4", "앞표지 실물 md5 = 라이브 표지", exists and real_md5 == book.get("cover_md5_live"),
            f"{os.path.basename(cover)} md5 {real_md5[:8] if real_md5 else '—'} · 라이브 {book.get('cover_md5_live', '—')[:8]}")
        vj = path_of(book.get("validation_json", ""))
        zone = None
        if os.path.isfile(vj):
            try:
                zone = (json.load(open(vj)).get("cover") or {}).get("checks", {}).get("barcode_zone")
            except Exception:
                zone = None
        add("C4b", "새 ISBN 바코드 자리 clean", zone == "clean", f"barcode_zone: {zone}")

    old_title = book["title_live"]
    expected_prev = f"Previously published as {old_title} by {c.get('author', 'Doking Press')}."
    prev = c.get("previously_published_as", "")
    add("C5", "Previously published as 문구", prev == expected_prev,
        f"{len(prev)}자 · 기대 문구와 {'일치' if prev == expected_prev else '불일치'}")
    head = c.get("description_head", "")
    first_line = head.splitlines()[0] if head else ""
    add("C5b", "설명 필드 맨 첫 줄", head.startswith(prev + "\n\n") and first_line == prev,
        f"첫 줄 {len(first_line)}자 · 빈 줄 뒤 본문 {'있음' if head.startswith(prev + chr(10) + chr(10)) else '없음'}")

    add("C6", "Edition number ≥ 2", isinstance(c.get("edition"), int) and c["edition"] >= 2,
        f"edition={c.get('edition')}")
    add("C7", "시리즈 번호 유지", c.get("series_number") == book.get("series_number"),
        f"후보 {c.get('series_number')} · 현행 {book.get('series_number')}")

    scan = " ".join([t, s, prev, " ".join(c.get("keywords", [])), head]).lower()
    hits = word_hits(scan, forbidden)
    add("C8", "금지 문구 0", not hits, "0건" if not hits else f"발견: {hits}")

    facts = fact_issues(book, t, s, c.get("keywords", []))
    f_fail = [m for sev, m in facts if sev == "FAIL"]
    f_warn = [m for sev, m in facts if sev == "WARN"]
    add("C9", "사실 정합(수·연령·단면)", not f_fail,
        "숫자·연령·단면 표기 일치" if not f_fail else "; ".join(f_fail))
    if f_warn:
        add("C9w", "사실 정합 참고", False, "; ".join(f_warn), severity="WARN")

    kw = c.get("keywords", [])
    ki = keyword_issues(book, kw, books, c["book"])
    fails = [m for sev, m in ki if sev == "FAIL"]
    warns = [m for sev, m in ki if sev == "WARN"]
    add("C10", "키워드 7칸·≤50자·중복/자매 0", not fails,
        f"7칸 · 최장 {max([len(k) for k in kw] or [0])}자" + ("" if not fails else " · " + "; ".join(fails)))
    if warns:
        add("C10w", "키워드 참고", False, "; ".join(warns), severity="WARN")
    covered = covered_keywords(t, s, kw)
    add("C10b", "키워드가 제목·부제 밖 새 검색 축", not covered,
        "7칸 모두 제목·부제에 없는 새 낱말 포함" if not covered
        else "제목·부제 단어로 이미 덮임(새 검색 축 0): " + ", ".join(covered), severity="WARN")

    isbn = c.get("isbn", "")
    if isbn.startswith(PLACEHOLDER_PREFIX):
        add("C11", "ISBN", True, f"{isbn} — D+1 KDP 무료 ISBN 발급 예약(새 번호 기록)")
    else:
        ok = isbn13_ok(isbn) and digits_of(isbn).startswith("9798") \
            and digits_of(isbn) != digits_of(book.get("isbn13", ""))
        add("C11", "새 ISBN-13", ok, f"{isbn} · 체크섬 {'OK' if isbn13_ok(isbn) else 'NG'} · 기존과 다름 {digits_of(isbn) != digits_of(book.get('isbn13', ''))}")

    return {"id": c["id"], "book": c["book"], "label": c.get("label", ""), "title": t, "subtitle": s,
            "rule_len": rule, "pdf_len": pdf, "checks": checks,
            "pass": all(ch["ok"] for ch in checks if ch["severity"] != "WARN")}


def live_audit(books: dict, rule: dict):
    rows = []
    for bid, b in books.items():
        t, s = b["title_live"], b["subtitle_live"]
        combo = len(t) + len(s) + 1
        notes = []
        if combo > rule["recommended_max"]:
            notes.append(f"⚠ 합계 {combo}자")
        kw = b.get("keywords_live") or []
        kw_fail = []
        if len(kw) != rule["keywords"]:
            kw_fail.append(f"키워드 {len(kw)}칸")
        over = [k for k in kw if len(k) > rule["keyword_max"]]
        if over:
            kw_fail.append(f"50자 초과 {over}")
        if b.get("single_sided") is False:
            bad = [k for k in kw if ONE_SIDED_RE.search(k)]
            if bad:
                notes.append(f"⚠ one-sided 키워드(카드 앞뒤 인쇄 책): {bad}")
        if b.get("single_sided") is True and not ONE_SIDED_RE.search(t + " " + s):
            notes.append("⚠ 단면 책인데 제목·부제에 one-sided 표기 없음")
        for sibling, sb in books.items():
            if sibling == bid:
                continue
            dup = [k for k in kw if any(k.lower() == x.lower() for x in sb.get("keywords_live") or [])]
            if dup:
                notes.append(f"⚠ {sb.get('label', sibling)}와 같은 키워드: {dup}")
        rows.append({"id": bid, "label": b.get("label", bid), "title_len": len(t), "subtitle_len": len(s),
                     "rule_len": combo, "pdf_len": len(t) + 2 + len(s), "keywords": len(kw),
                     "keyword_max": max([len(k) for k in kw] or [0]),
                     "notes": notes, "kw_fail": kw_fail})
    return rows


def to_md(report: dict) -> str:
    L = []
    L.append("# KDP 새 판 재출간 메타데이터 검사 결과 (reprint_meta_check)")
    L.append("")
    L.append(f"- 실행 시각: {report['ran_at']}")
    L.append(f"- 후보 파일: `{report['candidates_file']}`")
    L.append(f"- 판정: 후보 {report['summary']['total']}건 · 통과 {report['summary']['pass']} · 위반 {report['summary']['fail']}")
    L.append("")
    L.append("## 1. 후보별 검사")
    L.append("")
    L.append("| 후보 | 코드 | 검사 | 결과 | 값 |")
    L.append("| --- | --- | --- | --- | --- |")
    for c in report["candidates"]:
        for ch in c["checks"]:
            mark = "PASS" if ch["ok"] else ("WARN" if ch["severity"] == "WARN" else "FAIL")
            L.append(f"| `{c['id']}` | {ch['code']} | {ch['check']} | {mark} | {ch['detail'].replace('|', '/')} |")
    L.append("")
    L.append("## 2. 자수 시뮬레이션")
    L.append("")
    L.append("| 후보 | 제목 자수 | 부제 자수 | 합계(KDP 콜론 1) | 여유(200) | PDF 제목(\": \") | 표시 제목 미리보기 |")
    L.append("| --- | ---: | ---: | ---: | ---: | ---: | --- |")
    for c in report["candidates"]:
        disp = f"{c['title']}: {c['subtitle']}"
        L.append(f"| `{c['id']}` | {len(c['title'])} | {len(c['subtitle'])} | {c['rule_len']} | {200 - c['rule_len']} | {c['pdf_len']} | {disp[:110]}… |")
    L.append("")
    L.append("## 3. 현행 라이브 5권 점검")
    L.append("")
    L.append("| 책 | 제목 | 부제 | 합계 | PDF 제목 | 키워드 | 최장 키워드 | 비고 |")
    L.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |")
    for r in report["live"]:
        L.append(f"| {r['label']} | {r['title_len']} | {r['subtitle_len']} | {r['rule_len']} | {r['pdf_len']} | {r['keywords']} | {r['keyword_max']} | {' / '.join(r['notes']) or '—'} |")
    L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidates-file", default=DEFAULT_CANDIDATES)
    ap.add_argument("--only", action="append", help="후보 id (여러 번)")
    ap.add_argument("--json", dest="json_out")
    ap.add_argument("--md", dest="md_out")
    args = ap.parse_args()

    if not os.path.isfile(args.candidates_file):
        sys.stderr.write(f"후보 파일이 없습니다: {args.candidates_file}\n")
        return 1
    data = json.load(open(args.candidates_file, encoding="utf-8"))
    books = data["books"]
    forbidden = data.get("forbidden_words", [])
    cands = data["candidates"]
    if args.only:
        want = set(args.only)
        cands = [c for c in cands if c["id"] in want]
        if not cands:
            sys.stderr.write("--only 와 맞는 후보가 없습니다.\n")
            return 1

    results = [check_candidate(c, books, forbidden) for c in cands]
    live = live_audit(books, data.get("rule", {"recommended_max": 199, "keywords": 7, "keyword_max": 50}))
    failed = sum(1 for r in results if not r["pass"])
    now_kst = datetime.now(timezone(timedelta(hours=9))).isoformat(timespec="seconds")
    report = {
        "ran_at": now_kst,
        "generated_at": now_kst,
        "candidates_file": os.path.relpath(os.path.abspath(args.candidates_file), WORKSPACE),
        "summary": {"total": len(results), "pass": len(results) - failed, "fail": failed},
        "candidates": results,
        "live": live,
    }

    for r in results:
        print(f"\n== {r['id']} · {r['label']} — {'PASS' if r['pass'] else 'FAIL'}")
        print(f"   제목 {len(r['title'])}자 · 부제 {len(r['subtitle'])}자 · 합계 {r['rule_len']}자(KDP 콜론 1) / {r['pdf_len']}자(\": \")")
        for ch in r["checks"]:
            mark = "PASS" if ch["ok"] else ("WARN" if ch["severity"] == "WARN" else "FAIL")
            print(f"   [{mark}] {ch['code']:<3} {ch['check']:<30} {ch['detail']}")
    print("\n== 현행 라이브 5권 점검")
    for r in live:
        print(f"   {r['label']:<22} 제목+부제 {r['rule_len']:>3}자 · 키워드 {r['keywords']}칸(최장 {r['keyword_max']}자)"
              + (" · " + " / ".join(r["notes"]) if r["notes"] else ""))
    print(f"\n총 후보 {len(results)}건 · 통과 {len(results) - failed} · 위반 {failed}")

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
    if args.md_out:
        with open(args.md_out, "w", encoding="utf-8") as f:
            f.write(to_md(report))
    return 2 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
