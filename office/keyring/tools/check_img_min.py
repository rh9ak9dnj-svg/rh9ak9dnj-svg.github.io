#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""이미지 최소 규격 검사 — 가로·세로 '둘 다' 기준 이상인지 잰다.

  python3 office/keyring/tools/check_img_min.py office/keyring/assets/listing-12 [--min 2000]

왜: 12-09에 '2,000px대'라고 적어 **가로만 2000**인 3장(세로 1625/1464/820)이 통과했다.
Etsy 원문은 "width and height of at least 2000 pixels" — 두 축을 모두 잰다.
종료코드 1이면 미달 1장 이상.
"""
import glob
import os
import sys

try:
    from PIL import Image
except Exception:
    print("PIL 없음 — pip install pillow", file=sys.stderr)
    raise SystemExit(2)

MIN = 2000
args = [a for a in sys.argv[1:] if not a.startswith("--")]
for a in sys.argv[1:]:
    if a.startswith("--min"):
        MIN = int(a.split("=")[1]) if "=" in a else MIN

bad = []
rows = []
for d in args:
    for p in sorted(glob.glob(os.path.join(d, "*"))):
        if os.path.splitext(p)[1].lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        with Image.open(p) as im:
            w, h = im.size
        ok = w >= MIN and h >= MIN
        rows.append((os.path.basename(p), w, h, "OK" if ok else "미달"))
        if not ok:
            bad.append((p, w, h))

for name, w, h, s in rows:
    print(f"{s:4} {w}x{h} {name}")
print(f"— 기준 {MIN}x{MIN} · 검사 {len(rows)}장 · 미달 {len(bad)}장")
raise SystemExit(1 if bad else 0)
