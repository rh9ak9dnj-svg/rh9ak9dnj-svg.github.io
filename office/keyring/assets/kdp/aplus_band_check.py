#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A+ 밴드(Image & Text Overlay) 안전영역 검사기 — 눈 대신 숫자로 잰다.

왜 필요한가
  아마존 A+ '이미지 & 텍스트 오버레이' 모듈은 그림 오른쪽에 어두운 문안 상자를 덮는다.
  라이브 실측(2026-12-07 4호, 2026-12-13 1호): 상자 왼쪽 경계가 그림 폭의 65.6~69.1%,
  상자 오른쪽 경계가 92.8~94.8%. 그림 내용이 그 구간까지 뻗으면 상자에 가려 안 보인다.
  그래서 '내용 픽셀 bbox의 x 최대 비율 ≤ 60%' 를 밴드 제작 규칙으로 두고,
  이 검사기가 60%를 넘으면 **exit code 2** 로 멈춘다(다음 책에서 같은 사고 방지).

측정 방법
  1) PNG를 RGB로 열고(알파는 흰 배경에 합성), 네 모서리에서 배경색을 잡는다(--bg auto 기본).
  2) 배경과 채널 차이가 tolerance를 넘는 픽셀을 '내용'으로 본다.
  3) 내용 bbox의 x 최대(+1)/폭 = x%, y 최대(+1)/높이 = y%.
  4) x% > --safe(기본 60.0) 이면 그 파일은 FAIL, 전체 종료코드 2.

쓰는 법
  python3 tools/aplus_band_check.py work/aplus_13/b1_03_band_1940x600.png
  python3 tools/aplus_band_check.py cut-solve-mazes/work/aplus_5/05_03_band_1940x600.png --md docs/A+밴드_안전영역_측정_2026-12-14.md
  python3 tools/aplus_band_check.py kdp-project/work kdp-project/cut-solve-mazes --md out.md
  python3 tools/aplus_band_check.py kdp-project/work --include-archive   # 보관본까지 전수
  # 제작 스크립트에서:  subprocess.run([...], check=False).returncode == 2 -> 렌더 중단

보관본 제외 (2026-12-15 수정)
  디렉터리를 줄 때 `archive/`·`archive_*/`·`peek/` 아래 PNG는 **기본으로 건너뜁니다.**
  그 전에는 보관본(94~100%)이 같이 측정돼 `aplus_band_check.py work` 가 **항상 exit 2** 였고,
  폴더를 향한 렌더 게이트가 무조건 멈춰 실제로 쓸 수 없었습니다. 보관본까지 보려면
  `--include-archive`, 특정 보관 파일 하나만 재려면 파일 경로를 직접 주면 됩니다(제외 규칙은 폴더에만 적용).

종료코드
  0  전부 안전(60% 이하)
  2  하나 이상 60% 초과(가림 위험) — 수치를 출력한 뒤 멈춘다
  1  사용법 오류·읽을 수 없는 파일·측정할 밴드가 없음

옵션
  --safe 60.0      안전 한계(%)          --bg auto|white|#RRGGBB  배경 판정
  --tol 12         배경과의 채널 차이 허용치(2026-12-14 기준값: 1호 v2 57.1%·3권 57.9%·구 전폭 96.8% 재현)
  --min-aspect 2.0 디렉터리를 줄 때 밴드로 볼 최소 가로/세로 비율
  --preview-max-w 1000  프리뷰(축소본)도 같은 비율인지 함께 볼 때 쓰는 표시용(측정엔 영향 없음)
"""
import argparse
import json
import os
import sys

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.stderr.write("Pillow 가 필요합니다: python3 -m pip install pillow\n")
    sys.exit(1)

DEFAULT_SAFE = 60.0
DEFAULT_TOL = 12


def load_rgb(path):
    im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        im = Image.alpha_composite(bg, im)
    return im.convert("RGB")


def background(pixels, width, height, mode):
    """mode: 'auto' | 'white' | '#RRGGBB' -> (r,g,b)"""
    if mode == "white":
        return (255, 255, 255)
    if mode.startswith("#") and len(mode) == 7:
        return tuple(int(mode[i:i + 2], 16) for i in (1, 3, 5))
    # auto: 네 모서리 8x8 평균의 중앙값
    samples = []
    for cx, cy in ((0, 0), (width - 8, 0), (0, height - 8), (width - 8, height - 8)):
        cx = max(0, min(cx, width - 8))
        cy = max(0, min(cy, height - 8))
        n = r = g = b = 0
        for y in range(cy, min(cy + 8, height)):
            for x in range(cx, min(cx + 8, width)):
                pr, pg, pb = pixels[x, y]
                r += pr
                g += pg
                b += pb
                n += 1
        if n:
            samples.append((r / n, g / n, b / n))
    samples.sort(key=lambda t: t[0] + t[1] + t[2])
    mid = samples[len(samples) // 2]
    return tuple(int(round(v)) for v in mid)


def measure(path, tol=DEFAULT_TOL, bg_mode="auto"):
    im = load_rgb(path)
    width, height = im.size
    px = im.load()
    bg = background(px, width, height, bg_mode)
    br, bgc, bb = bg
    x_min = y_min = None
    x_max = y_max = -1
    count = 0
    for y in range(height):
        for x in range(width):
            r, g, b = px[x, y]
            if abs(r - br) > tol or abs(g - bgc) > tol or abs(b - bb) > tol:
                count += 1
                if x_min is None or x < x_min:
                    x_min = x
                if x > x_max:
                    x_max = x
                if y_min is None or y < y_min:
                    y_min = y
                if y > y_max:
                    y_max = y
    if x_max < 0:
        return {"path": path, "width": width, "height": height, "bg": bg,
                "empty": True, "x_pct": 0.0, "y_pct": 0.0, "content_px": 0,
                "x_max": -1, "y_max": -1}
    # +1: 픽셀 '개수' 기준 끝 좌표(1124/1940 = 57.9% 처럼 지금까지 쓴 값과 같은 셈법)
    return {
        "path": path, "width": width, "height": height, "bg": bg, "empty": False,
        "x_pct": 100.0 * (x_max + 1) / width,
        "y_pct": 100.0 * (y_max + 1) / height,
        "x_min": x_min, "x_max": x_max, "y_min": y_min, "y_max": y_max,
        "content_px": count,
    }


def _is_archived(path):
    """보관본·폐기 초안인가 — archive/ , archive_YYYY-MM-DD/ , peek/ 아래면 True."""
    parts = os.path.realpath(path).split(os.sep)
    return any(p == "archive" or p.startswith("archive_") or p == "peek" for p in parts)


def collect(paths, min_aspect, include_archive=False, name_filter="band"):
    """(측정할 파일 목록, 건너뛴 보관본 수) 를 돌려준다.

    폴더를 줄 때는 보관본을 기본으로 건너뛴다 — 보관본은 사고 전 판본이라 언제나
    기준을 넘고, 그것 때문에 폴더 게이트가 항상 exit 2가 되면 검사기가 쓸모없어진다.
    또 폴더에서는 파일명에 `band`가 든 PNG만 밴드로 본다(브라우저 스크린샷·책 내지
    같은 다른 PNG가 섞이면 폴더 게이트가 또 무조건 실패한다). 둘 다 끄려면
    `--include-archive` / `--any-name`.
    파일을 직접 지정하면 이 규칙은 적용되지 않는다.
    """
    out = []
    skipped = 0
    for p in paths:
        if os.path.isdir(p):
            for root, _dirs, files in os.walk(p):
                for f in sorted(files):
                    if not f.lower().endswith(".png"):
                        continue
                    if name_filter and name_filter.lower() not in f.lower():
                        continue
                    fp = os.path.join(root, f)
                    if not include_archive and _is_archived(fp):
                        try:
                            w, h = Image.open(fp).size
                        except Exception:
                            continue
                        if h and w / h >= min_aspect:
                            skipped += 1
                        continue
                    try:
                        w, h = Image.open(fp).size
                    except Exception:
                        continue
                    if h and w / h >= min_aspect:
                        out.append(fp)
        elif os.path.isfile(p):
            out.append(p)
        else:
            raise SystemExit("없는 경로: %s" % p)
    # 중복 제거(순서 유지)
    seen, uniq = set(), []
    for p in out:
        rp = os.path.realpath(p)
        if rp not in seen:
            seen.add(rp)
            uniq.append(p)
    return uniq, skipped


def fmt_row(r, safe):
    if r["empty"]:
        return "| `%s` | %d×%d | — | — | — | ⚠ 빈 그림 |" % (r["path"], r["width"], r["height"])
    gap_px = int(round(r["width"] * safe / 100.0)) - (r["x_max"] + 1)
    return "| `%s` | %d×%d | %d | **%.1f%%** | %.1f%% | %s (%+d px) |" % (
        r["path"], r["width"], r["height"], r["x_max"] + 1, r["x_pct"], r["y_pct"],
        "✅ PASS" if r["x_pct"] <= safe else "❌ FAIL", -gap_px)


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("paths", nargs="+", help="PNG 파일 또는 디렉터리")
    ap.add_argument("--safe", type=float, default=DEFAULT_SAFE, help="안전 한계 %% (기본 60)")
    ap.add_argument("--tol", type=int, default=DEFAULT_TOL)
    ap.add_argument("--bg", default="auto")
    ap.add_argument("--min-aspect", type=float, default=2.0)
    ap.add_argument("--md", default="", help="마크다운 표를 남길 경로")
    ap.add_argument("--json", dest="json_out", default="", help="JSON 결과를 남길 경로")
    ap.add_argument("--fail-json", default="")
    ap.add_argument("--include-archive", action="store_true",
                    help="폴더를 줄 때 archive/·peek/ 보관본까지 측정(기본은 제외)")
    ap.add_argument("--any-name", action="store_true",
                    help="폴더에서 파일명 'band' 필터를 끄고 모든 PNG를 잰다")
    args = ap.parse_args()

    files, skipped = collect(args.paths, args.min_aspect, args.include_archive,
                             name_filter="" if args.any_name else "band")
    if not files:
        sys.stderr.write("측정할 밴드 PNG 가 없습니다")
        if skipped:
            sys.stderr.write(" (보관본 %d개는 기본 제외 — --include-archive 로 포함)" % skipped)
        sys.stderr.write("\n")
        return 1

    results = []
    for fp in files:
        try:
            results.append(measure(fp, args.tol, args.bg))
        except Exception as e:
            sys.stderr.write("읽기 실패 %s: %s\n" % (fp, e))
            return 1

    bad = [r for r in results if (not r["empty"]) and r["x_pct"] > args.safe]
    lines = []
    lines.append("| 파일 | 크기 | 내용 x_max | x 최대 | y 최대 | 판정 (한계 %g%% 대비) |" % args.safe)
    lines.append("| --- | --- | --- | --- | --- | --- |")
    for r in results:
        lines.append(fmt_row(r, args.safe))
    table = "\n".join(lines)
    print(table)
    print("\n총 %d개 · 통과 %d · 위반 %d · 한계 %.1f%%"
          % (len(results), len(results) - len(bad), len(bad), args.safe))
    if skipped:
        print("보관본 %d개는 기본 제외(측정 대상 아님) — 필요하면 --include-archive" % skipped)
    if bad:
        print("\n❌ 가림 위험 — 아래 파일은 내용이 폭의 %.1f%%를 넘어 문안 상자(x 65.6~94.8%%) 아래로 들어갑니다:"
              % args.safe)
        for r in bad:
            print("   %s  x=%.1f%% (x_max %dpx / 폭 %dpx)" % (r["path"], r["x_pct"], r["x_max"] + 1, r["width"]))

    if args.md:
        os.makedirs(os.path.dirname(args.md) or ".", exist_ok=True)
        with open(args.md, "w", encoding="utf-8") as f:
            f.write(table + "\n\n총 %d개 · 통과 %d · 위반 %d · 한계 %.1f%%\n"
                    % (len(results), len(results) - len(bad), len(bad), args.safe))
    if args.json_out:
        os.makedirs(os.path.dirname(args.json_out) or ".", exist_ok=True)
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump({"safe_pct": args.safe, "tol": args.tol, "bg": args.bg,
                       "count": len(results), "violations": len(bad), "files": results},
                      f, ensure_ascii=False, indent=1)

    if bad:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
