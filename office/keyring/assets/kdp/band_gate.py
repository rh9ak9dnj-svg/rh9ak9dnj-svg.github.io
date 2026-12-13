#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""제작 스크립트용 밴드 게이트 — A+ 오버레이 밴드는 내용 x가 폭의 60%를 넘으면 여기서 멈춘다.

  from band_gate import assert_band_safe
  assert_band_safe(OUT / "b1_03_band_1940x600.png")   # 60% 초과면 SystemExit

숫자 측정은 tools/aplus_band_check.py 가 한다(같은 폴더). 이 파일은 그걸 부르는 두 줄짜리 문이다.
"""
import importlib.util
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_cache = None


def _checker():
    global _cache
    if _cache is None:
        path = os.path.join(_HERE, "aplus_band_check.py")
        spec = importlib.util.spec_from_file_location("aplus_band_check", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _cache = mod
    return _cache


def assert_band_safe(png, safe=60.0, quiet=False):
    """밴드 PNG의 내용 bbox x 비율을 재서 safe(%)를 넘으면 SystemExit(2)."""
    r = _checker().measure(str(png))
    if r["empty"]:
        raise SystemExit("A+ 밴드가 비어 있습니다: %s" % png)
    if r["x_pct"] > safe:
        sys.stderr.write(
            "A+ 밴드 내용이 폭의 %.1f%% (한계 %.1f%%) — 문안 상자(x 65.6~94.8%%)에 가립니다: %s\n"
            "  band_left(frac=0.58) 로 다시 그리세요\n" % (r["x_pct"], safe, png))
        raise SystemExit(2)
    if not quiet:
        sys.stderr.write("A+ band OK — %s x=%.1f%% (한계 %.1f%%)\n" % (png, r["x_pct"], safe))
    return r


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.stderr.write("사용: python3 tools/band_gate.py <band.png> [<band.png> ...]\n")
        sys.exit(1)
    for p in sys.argv[1:]:
        assert_band_safe(p)
