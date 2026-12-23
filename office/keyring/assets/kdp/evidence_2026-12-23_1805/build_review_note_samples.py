#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T-240 별도 1쪽 샘플 빌드 — 3호 가위놀이 · 2권 컷&페이스트 · 3권 미로 (2026-12-23)

무엇을 하는가
  `review_page=True` 옵션으로 세 책의 T-240 백매터 1쪽('an honest review on Amazon'
  활동북 문안) 샘플 PDF만 만든다. 기존 "You Did It!" 쪽에 섞여 있던 리뷰 요청 2줄은
  샘플에서 빠지고, 시리즈 소개·저작권은 그 쪽에 그대로 남는다. 쪽수 표기와 새 쪽
  번호는 +1(105/107/107)로 맞춰진다.

  기본 빌드 산출물(`build/interior.pdf`, `build/plan.json`)은 절대 건드리지 않는다.
  샘플은 각 build/ 폴더의 `interior_review_note_sample.pdf` 와
  `plan_review_note_sample.json` 으로만 쓴다.

쓰는 법
  python3 kdp-project/tools/build_review_note_samples.py
  python3 kdp-project/tools/build_review_note_samples.py --json out.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # kdp-project
for sub in ("scissor-skills", "cut-and-paste", "cut-solve-mazes"):
    p = str(ROOT / sub)
    if p not in sys.path:
        sys.path.insert(0, p)


def _md5(path: Path) -> str:
    h = hashlib.md5()
    h.update(path.read_bytes())
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", dest="json_out")
    args = ap.parse_args()

    from scissorkit import build as b3, spec as s3
    from cutpaste import build as b2, spec as s2
    from mazes import pages as m3, spec as sm3
    import fitz

    paths = {
        "3호 가위놀이": b3.build_interior(review_page=True),
        "2권 컷&페이스트": b2.build_interior(review_page=True),
        "3권 미로": ROOT / "cut-solve-mazes" / "build" / "interior_review_note_sample.pdf",
    }
    info = m3.build(str(paths["3권 미로"]), review_page=True)
    (ROOT / "cut-solve-mazes" / "build" / "plan_review_note_sample.json").write_text(
        json.dumps(info, ensure_ascii=False, indent=1))

    live = {
        "3호 가위놀이": ROOT / "scissor-skills" / "build" / "interior.pdf",
        "2권 컷&페이스트": ROOT / "cut-and-paste" / "build" / "interior.pdf",
        "3권 미로": ROOT / "cut-solve-mazes" / "build" / "interior.pdf",
    }
    base = {"3호 가위놀이": s3.PAGE_COUNT, "2권 컷&페이스트": s2.PAGE_COUNT,
            "3권 미로": sm3.PAGE_COUNT}
    results = []
    for label, path in paths.items():
        doc = fitz.open(path)
        last = doc[-1].get_text()
        results.append({
            "book": label,
            "sample": str(path.relative_to(ROOT)),
            "pages": doc.page_count,
            "expected_pages": base[label] + 1,
            "bytes": path.stat().st_size,
            "md5": _md5(path),
            "last_page": doc.page_count,
            "last_has_title": "A NOTE FROM THE PUBLISHER" in last,
            "last_has_honest": "an honest review on Amazon" in last,
            "live_live_pages": fitz.open(live[label]).page_count,
            "live_md5": _md5(live[label]),
            "live_bytes": live[label].stat().st_size,
            "ok": (doc.page_count == base[label] + 1
                   and "A NOTE FROM THE PUBLISHER" in last
                   and "an honest review on Amazon" in last
                   and fitz.open(live[label]).page_count == base[label]),
        })
        print(f"[{'OK' if results[-1]['ok'] else 'FAIL'}] {label}: {doc.page_count}쪽 "
              f"({path.stat().st_size:,}B · md5 {results[-1]['md5'][:8]}) · "
              f"live {results[-1]['live_live_pages']}쪽 md5 {results[-1]['live_md5'][:8]}")

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(results, ensure_ascii=False, indent=1))
    return 0 if all(r["ok"] for r in results) else 2


if __name__ == "__main__":
    sys.exit(main())
