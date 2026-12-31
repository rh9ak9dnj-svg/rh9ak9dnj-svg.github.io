#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Amazon 상세 캡처 상단 우측 계정 헤더(A-98) 가림 자동 점검 (2026-12-28 신설 · T-372 ④)

무엇을 재는가
  Amazon 공개 상세 캡처(1920px 폭 기준)의 상단 우측 계정 헤더 영역
  `x 1588~1714 · y 10~50` 에서 검정 픽셀(R, G, B 각 <= 15)의 비율을 계산한다.
  이 영역은 12-27 18:05 Amazon 상세 캡처 4장에서 계정 표시 이름(`Hello, …` /
  `Account & Lists`)을 `#000000` 검은 박스로 덮은 좌표다(A-98).
  판정: 검정 비율 >= 99%(기본) 이면 PASS(가려짐) · 미만이면 FAIL(가림 누락, exit 1).
  해상도가 다르면 폭 비율(w / 1920)로 같은 영역을 환산한다.

쓰는 법
  python3 kdp-project/tools/check_amazon_header_masked.py <캡처.png> [<캡처.png> ...]
  python3 kdp-project/tools/check_amazon_header_masked.py --dir <폴더> --glob 'amazon_*.png'
  ... --min-ratio 0.99  --channel-max 15  --json out.json
  ... --min-files 4   # 이 회차에 찍어야 할 캡처 수 — 하나라도 빠지면 exit 1 (2026-12-29 T-380 추기)

  --min-files: glob 이 찾은 파일이 이 수보다 적으면 PASS 여도 실패(exit 1)로 끝낸다.
  (예: 4권 캡처 회차에 3장만 남았는데 3/3 PASS 로 통과하던 빈틈을 막는다. 기본 1.)

종료코드
  0  전부 PASS (그리고 파일 수 >= --min-files)
  1  하나라도 FAIL · 파일 없음 · 파일 수 < --min-files · 사용법 오류
  2  PIL(Pillow) 없음
"""
from __future__ import annotations

import argparse
import glob as globmod
import hashlib
import json
import os
import sys
from datetime import datetime, timedelta, timezone

# 1920px 폭 기준 좌표 (12-27 18:05 A-98 재마스킹 4장 공통)
REF_W = 1920
BOX_REF = (1588, 10, 1714, 50)  # x0, y0, x1, y1 (x1·y1 미포함)


def md5(path: str) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def region_for(width: int, height: int):
    """1920px 폭 기준 영역을 이미지 폭 비율로 환산하고 경계 안으로 자른다."""
    s = width / float(REF_W)
    x0 = int(round(BOX_REF[0] * s))
    y0 = int(round(BOX_REF[1] * s))
    x1 = int(round(BOX_REF[2] * s))
    y1 = int(round(BOX_REF[3] * s))
    x0 = max(0, min(width, x0))
    x1 = max(0, min(width, x1))
    y0 = max(0, min(height, y0))
    y1 = max(0, min(height, y1))
    return x0, y0, x1, y1


def check_file(path: str, min_ratio: float, channel_max: int):
    from PIL import Image

    with Image.open(path) as im:
        rgb = im.convert("RGB")
        w, h = rgb.size
        x0, y0, x1, y1 = region_for(w, h)
        total = max(0, x1 - x0) * max(0, y1 - y0)
        dark = 0
        if total > 0:
            raw = rgb.crop((x0, y0, x1, y1)).tobytes()  # RGB 3바이트/픽셀
            for i in range(0, len(raw), 3):
                if raw[i] <= channel_max and raw[i + 1] <= channel_max and raw[i + 2] <= channel_max:
                    dark += 1
    ratio = (dark / total) if total else 0.0
    ok = total > 0 and ratio >= min_ratio
    return {
        "file": os.path.basename(path),
        "md5": md5(path),
        "width": w,
        "height": h,
        "region": [x0, y0, x1, y1],
        "pixels": total,
        "dark": dark,
        "ratio": round(ratio, 6),
        "verdict": "PASS" if ok else "FAIL",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Amazon 상세 캡처 상단 우측 계정 헤더(A-98) 가림 자동 점검")
    ap.add_argument("paths", nargs="*", help="캡처 PNG 경로(여러 개)")
    ap.add_argument("--dir", help="캡처 폴더 — --glob 패턴으로 파일을 찾는다")
    ap.add_argument("--glob", default="amazon_*.png", help="--dir 안에서 찾을 파일 패턴 (기본 amazon_*.png)")
    ap.add_argument("--min-ratio", type=float, default=0.99, help="PASS 기준 검정 픽셀 비율 (기본 0.99)")
    ap.add_argument("--channel-max", type=int, default=15, help="검정으로 볼 RGB 상한 (기본 15)")
    ap.add_argument("--min-files", type=int, default=1,
                    help="기대하는 최소 캡처 수 — 이보다 적으면 실패(exit 1) (기본 1)")
    ap.add_argument("--json", dest="json_out", help="결과 JSON 저장 경로")
    args = ap.parse_args()

    paths = list(args.paths)
    if args.dir:
        if os.path.isfile(args.dir):
            paths.append(args.dir)
        elif os.path.isdir(args.dir):
            paths.extend(sorted(globmod.glob(os.path.join(args.dir, args.glob))))
        else:
            sys.stderr.write(f"폴더가 없습니다: {args.dir}\n")
            return 1
    # 중복 제거(순서 유지)
    seen = set()
    uniq = []
    for p in paths:
        if p not in seen:
            seen.add(p)
            uniq.append(p)
    paths = uniq
    if not paths:
        sys.stderr.write("점검할 캡처가 없습니다. 경로를 주거나 --dir <폴더> [--glob 패턴] 을 쓰세요.\n")
        return 1
    missing = [p for p in paths if not os.path.isfile(p)]
    if missing:
        sys.stderr.write("파일이 없습니다: " + ", ".join(missing) + "\n")
        return 1
    if len(paths) < args.min_files:
        sys.stderr.write("파일 수 부족: %d장 < 기대 최소 %d장 (--min-files) — 캡처가 빠졌습니다: %s\n"
                         % (len(paths), args.min_files, ", ".join(os.path.basename(p) for p in paths)))
        return 1

    try:
        import PIL  # noqa: F401
    except Exception:
        sys.stderr.write("PIL(Pillow)이 없어 픽셀을 읽을 수 없습니다.\n")
        return 2

    now_kst = datetime.now(timezone(timedelta(hours=9))).isoformat(timespec="seconds")
    print(f"Amazon 상세 캡처 계정 헤더 가림 자동 점검 (A-98 · T-372 ④) — 실행 시각: {now_kst}")
    print(f"영역: x 1588~1714 · y 10~50 (1920px 폭 기준, 다른 폭은 너비 비율 환산) · "
          f"기준: RGB 각 <= {args.channel_max} 인 픽셀 비율 >= {args.min_ratio:.0%} 이면 PASS · 최소 파일 수 {args.min_files}")
    results = []
    for p in paths:
        r = check_file(p, args.min_ratio, args.channel_max)
        results.append(r)
        x0, y0, x1, y1 = r["region"]
        print(f"{r['verdict']}  {r['file']}  {r['width']}x{r['height']}  "
              f"region x{x0}-{x1} y{y0}-{y1}  black {r['dark']}/{r['pixels']} = {r['ratio']*100:.2f}%  md5 {r['md5']}")
    passed = sum(1 for r in results if r["verdict"] == "PASS")
    total_n = len(results)
    ok = passed == total_n and total_n >= args.min_files
    print(f"결과: {passed}/{total_n} PASS (최소 파일 수 {args.min_files} · exit {0 if ok else 1})")

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump({
                "ran_at": now_kst,
                "rule": {"box_ref_1920": list(BOX_REF), "min_ratio": args.min_ratio,
                         "channel_max": args.channel_max, "min_files": args.min_files},
                "summary": {"total": total_n, "pass": passed, "fail": total_n - passed},
                "results": results,
            }, f, ensure_ascii=False, indent=1)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
