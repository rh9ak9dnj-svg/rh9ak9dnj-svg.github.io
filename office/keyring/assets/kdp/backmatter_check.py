#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""백매터 리뷰 요청 정책 검사기 (2026-12-21 신설 · T-240 정책 문서 기반)

무엇을 재는가
  KDP 내지 PDF 5권(1호 워드서치·3호 가위놀이·2권 컷&페이스트·3권 미로·4호 카쿠로)과
  T-240 별도 1쪽 개정판 샘플 5종(1호 123쪽·3호 105쪽·2권 107쪽·3권 107쪽·4호 147쪽)을
  열어, 책 안의 '리뷰 요청' 문구가
  `KDP_백매터_리뷰요청_정책_및_갱신절차_2026-12-16.md`의 5조건을 지키는지 본다.

  1) 리뷰 요청은 1쪽 이하이고 그 쪽이 책의 마지막 쪽이어야 한다
  2) 대가·조건·방향 표현이 없어야 한다 — 5점/별점·기프트카드·할인·쿠폰·링크·QR·달러표시 0건
  3) 요청 문구에 honest/짧은 리뷰 권유가 실제로 있어야 한다 (no incentive)
  4) AI 고지 문장의 "reviewed by the author" 는 리뷰 요청으로 세지 않는다
  5) 카쿠로 기본 내지(146쪽)는 아직 리뷰 요청이 없다 → 개정판에서 review_page=True
  6) (권고) 리뷰 요청 쪽에 다른 책 소개·저작권·쪽수 판매 문구를 섞지 않는다 —
     위반이 아닌 T-240 "추가 권고"라 FAIL로 하지 않고 `mixed_with_promotion`
     경고로만 남긴다. 현행 3호·2권·3권 104/106쪽 마지막 쪽은 혼재(개정 샘플은 분리).

쓰는 법
  python3 kdp-project/tools/backmatter_check.py
  python3 kdp-project/tools/backmatter_check.py --json out.json
  python3 kdp-project/tools/backmatter_check.py a.pdf b.pdf

종료코드
  0  위반 0
  2  위반 있음
  1  사용법 오류 · PDF 없음
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOKS = [
    ("1호 워드서치", "build/book1/interior.pdf"),
    ("3호 가위놀이", "scissor-skills/build/interior.pdf"),
    ("2권 컷&페이스트", "cut-and-paste/build/interior.pdf"),
    ("3권 미로", "cut-solve-mazes/build/interior.pdf"),
    ("4호 카쿠로", "kakuro/build/interior.pdf"),
    ("1호 워드서치 개정판 샘플", "build/book1/interior_review_note_sample.pdf"),
    ("3호 가위놀이 개정판 샘플", "scissor-skills/build/interior_review_note_sample.pdf"),
    ("2권 컷&페이스트 개정판 샘플", "cut-and-paste/build/interior_review_note_sample.pdf"),
    ("3권 미로 개정판 샘플", "cut-solve-mazes/build/interior_review_note_sample.pdf"),
    ("4호 카쿠로 개정판 샘플", "kakuro/build/interior_review_note_sample.pdf"),
]

# "review" alone also matches the AI disclosure "reviewed by the author".
REQUEST = re.compile(r"honest review|short review|review helps|leave a review|write a review",
                     re.I)
FORBIDDEN = ["5 star", "5-star", "five star", "gift card", "giftcard", "discount",
             "coupon", "http", "www.", "qr code", "free bonus", "$"]
# T-240 추가 권고(혼재 금지) — 글자 간격이 있는 헤더는 추출 시 사이에 공백이 생기므로
# 띄어쓰기 없는 문구만 본다.
PROMO = ("book 1", "book 2", "book 3", "coming soon", "single-sided pages",
         "copyright")


def check_book(label: str, path: str) -> dict:
    doc = fitz.open(path)
    n = doc.page_count
    pages = [(i + 1, doc[i].get_text()) for i in range(n)]
    req = [(no, t) for no, t in pages if REQUEST.search(t)]
    problems: list[str] = []
    if len(req) > 1:
        problems.append(f"review request on {len(req)} pages: {[no for no, _ in req]}")
    for no, text in req:
        if no != n:
            problems.append(f"review request on page {no} is not the last page ({n})")
        low = text.lower()
        hits = [w for w in FORBIDDEN if w in low]
        if hits:
            problems.append(f"page {no}: forbidden wording {hits}")
        if "honest review" not in low and "short review" not in low:
            problems.append(f"page {no}: no honest/short review wording")
    snippet = ""
    if req:
        for line in req[0][1].splitlines():
            if REQUEST.search(line):
                snippet = line.strip()
                break
    mixed = False
    if req:
        low_req = req[0][1].lower()
        mixed = any(w in low_req for w in PROMO)
    return {
        "book": label,
        "path": os.path.relpath(path, os.path.dirname(ROOT)),
        "pages": n,
        "review_pages": [no for no, _ in req],
        "wording": snippet,
        "problems": problems,
        "mixed_with_promotion": mixed,
        "ok": not problems,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pdfs", nargs="*")
    ap.add_argument("--json", dest="json_out")
    args = ap.parse_args()

    targets = ([(os.path.basename(p), p) for p in args.pdfs] if args.pdfs
               else [(label, os.path.join(ROOT, rel)) for label, rel in BOOKS])
    results = []
    for label, path in targets:
        if not os.path.isfile(path):
            print(f"[MISSING] {label}: {path}")
            if args.pdfs:
                return 1
            continue
        results.append(check_book(label, path))

    bad = 0
    for r in results:
        mark = "PASS" if r["ok"] else "FAIL"
        if not r["ok"]:
            bad += 1
        pages = ", ".join(str(p) for p in r["review_pages"]) or "없음"
        mix = " · ⚠ 혼재(T-240 추가 권고)" if r.get("mixed_with_promotion") else ""
        print(f"[{mark}] {r['book']:<22} {r['pages']:>3}쪽 · 리뷰 요청 쪽 {pages:<6} · {r['wording'] or '—'}{mix}")
        for pr in r["problems"]:
            print(f"         → {pr}")
    mixed_n = sum(1 for r in results if r.get("mixed_with_promotion"))
    print(f"\n총 {len(results)}권 · 통과 {len(results) - bad} · 위반 {bad} · 혼재 경고 {mixed_n}")
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=1)
    return 2 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
