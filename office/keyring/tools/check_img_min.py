#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""이미지 규격 검사 — 가로·세로 '둘 다' 기준 이상인지 잰다.

  python3 office/keyring/tools/check_img_min.py office/keyring/assets/listing-12 [--min 2000]

왜: 12-09에 '2,000px대'라고 적어 **가로만 2000**인 3장(세로 1625/1464/820)이 통과했다.
두 축을 모두 재야 같은 실수가 반복되지 않는다.

[12-12 18:00 정정 — 근거 등급] 브이1 16시 K2가 Etsy 공식 도움말을 직접 열람한 결과,
2000px은 **'권장(We recommend)'**이고 *"We recommend your listing photos have a width and
height of at least 2000 pixels or more."* 로 적혀 있다. 하한으로 못 박힌 문장은
**첫 사진 635px**(검색 하위 노출 회피)뿐이다. 따라서 이 도구의 '미달'은
**정책 위반이 아니라 우리 내부 기준(양 축 2000) 미달**이다. 결재·보고에 쓸 때
'업로드 거절 요건'처럼 적지 않는다. 종료코드 1은 '내부 기준 미달 1장 이상'.

[12-13 17:30 정정 — 거짓 통과] 경로를 잘못 주면(오타·삭제된 폴더) glob 이 0장을 돌려주고
'검사 0장 · 미달 0장' 으로 **exit 0** 이 났다. 즉 **아무것도 안 재고 '통과'라고 말하는**
구멍이 있었다(같은 회차 실측: `check_img_min.py assets/listing-12/*.jpg` → 0장·exit 0).
이제 **인자로 준 폴더에서 0장이 나오면 exit 2(검사 불가)** 로 멈춘다. '미달 0장'과
'못 쟀다'는 다른 사건이다. 인자를 아예 안 준 경우도 사용법을 찍고 exit 2.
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
missing = []
if not args:
    print("사용법: check_img_min.py <폴더> [<폴더> ...] [--min=2000]", file=sys.stderr)
    print("!! 인자가 없어 아무것도 재지 않았습니다(exit 2).", file=sys.stderr)
    raise SystemExit(2)
for d in args:
    if not os.path.exists(d):
        missing.append(d)
        continue
    before = len(rows)
    targets = [d] if os.path.isfile(d) else sorted(glob.glob(os.path.join(d, "*")))
    for p in targets:
        if os.path.splitext(p)[1].lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        with Image.open(p) as im:
            w, h = im.size
        ok = w >= MIN and h >= MIN
        rows.append((os.path.basename(p), w, h, "OK" if ok else "미달"))
        if not ok:
            bad.append((p, w, h))
    if len(rows) == before:
        missing.append(d + " (이미지 0장)")

for name, w, h, s in rows:
    print(f"{s:4} {w}x{h} {name}")
print(f"— 내부 기준 {MIN}x{MIN} · 검사 {len(rows)}장 · 미달 {len(bad)}장")
print("  (Etsy 원문은 2000px을 '권장'으로 적고, 하한은 첫 사진 635px — 미달은 정책 위반이 아님)")
if missing:
    print("!! 검사 불가 — 이미지를 못 찾은 경로:", file=sys.stderr)
    for m in missing:
        print("   -", m, file=sys.stderr)
    print("!! '미달 0장'이 아니라 '못 쟀다'입니다(exit 2).", file=sys.stderr)
    raise SystemExit(2)
raise SystemExit(1 if bad else 0)
