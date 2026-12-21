#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Etsy 리스팅 초안 검증기 — 12종·24종 공용 (2026-12-16 신설, T-249).

무엇을 재는가
  Etsy 등록 화면에 그대로 옮겨 넣는 초안 마크다운 1장을 읽어, 등록 화면이 거절하거나
  검색에서 손해가 나는 값을 **숫자로** 잡는다. 눈으로 세지 않는다.

  1) 제목        ≤ 140자                        (Etsy 제목 상한)
  2) 태그        정확히 13개 · 각 ≤ 20자 · 중복 0 (Etsy 태그 상한)
  3) 첫 문장     ≤ 160자                        (검색·모바일 미리보기 잘림 경계)
  4) 가격        $4.90 또는 $5.90 인가, 그리고 초안이 적은 순액이
                 수수료식과 맞는가
                   · 검색·직접 유입 : P × 0.87 − 0.50   (거래 6.5% + 한국 결제 6.5% + $0.30 → 13% + 0.50)
                   · Offsite Ads 15%: P × 0.72 − 0.50   (위 + 광고 15%)
  5) 배포 ZIP    파일이 실제로 있는가 · 바이트 · md5 · testzip 무결성 · 항목 수
                 (초안 §0 표의 `배포 ZIP` 행에서 파일명·바이트·md5·항목 수를 읽어 대조)

  부가(exit code 에 영향 없음): 같은 표의 `리스팅 이미지` ZIP 도 있으면 함께 대조한다.

  2026-12-19 18:05 회차 강화(15 → 20검사/장):
  6) 제목의 세트 수(`12`/`24`) = 배포 ZIP 안 PNG 수
  7) 첫 문장의 세트 수 = 배포 ZIP 안 PNG 수
  8) 리스팅 이미지 ZIP 항목 전량이 2000×2000 JPEG
  9) 리스팅 이미지 ZIP 각 항목 = `listing-<N>/` 실제 파일과 바이트·md5 일치,
     항목 수 = ZIP 이미지 수
 10) 같은 폴더의 `Etsy_<N>종_1번슬롯_최종본_*.md` §2 alt 표 = 정확히 10행 · 각 ≤ 250자

  2026-12-21 18:05 회차 강화(20 → 23검사/장):
 11) 금지 표기 0건 — 제목·태그·첫 문장·설명 본문(§3-2)에 hand drawn·AI generated·
     타 플랫폼/브랜드명(Amazon·KDP·Creative Fabrica·Etsy)·Midjourney 0건
 12) 최종본 §1 이미지 표의 md5 = `listing-<N>/` 실물 파일 md5
 13) 리스팅 ZIP = 최종본의 보유 이미지 목록 그대로(contact-sheet 미포함,
     00-hero-labeled.jpg가 첫 항목)

왜 이 검사기가 필요한가
  2026-12-15 24종 초안과 12종 초안을 손으로 대조했다. 태그 13개·제목 131자 같은 값은
  한 글자만 고쳐도 조용히 어긋나고, ZIP 은 md5 만 적어 두면 파일이 바뀐 것을 아무도
  모른다. 샵이 열리기 전에 이 검사를 통과시켜 두면, 게시 당일에는 등록 화면에서
  거절당하는 일이 없다.

쓰는 법
  (저장소 안 사본) cd repo-doking4 && python3 office/keyring/assets/kdp/verify_etsy_listing.py
  (작업 사본)      python3 kdp-project/tools/verify_etsy_listing.py
  python3 kdp-project/tools/verify_etsy_listing.py                       # 두 초안 전부(기본 경로)
  python3 kdp-project/tools/verify_etsy_listing.py <초안.md> [<초안2.md> ...]
  python3 kdp-project/tools/verify_etsy_listing.py --json out.json --md out.md
  python3 kdp-project/tools/verify_etsy_listing.py <초안.md> --assets repo-doking4/office/keyring/assets

종료코드
  0  전부 통과
  2  하나 이상 위반 (어느 항목이 왜 틀렸는지 출력한 뒤 멈춘다)
  1  사용법 오류 · 초안을 읽을 수 없음 · 초안에서 값을 못 찾음
"""
import argparse
import glob
import hashlib
import json
import os
import re
import sys
import zipfile

try:
    from PIL import Image as _PILImage
except Exception:  # Pillow 없이도 기존 15검사는 돈다
    _PILImage = None

DEFAULT_DRAFTS = [
    "repo-doking4/office/keyring/assets/kdp/Etsy_12종_리스팅_초안_2026-12-15.md",
    "repo-doking4/office/keyring/assets/kdp/Etsy_24종_리스팅_초안_2026-12-15.md",
]
DEFAULT_ASSETS = [
    "repo-doking4/office/keyring/assets",
    "repo-doking4/office/keyring/assets/patterns-12",
    "repo-doking4/office/keyring/assets/patterns-24",
    "repo-doking4/office/keyring/assets/listing-12",
    "repo-doking4/office/keyring/assets/listing-24",
]
TITLE_MAX = 140
TAG_N = 13
TAG_MAX = 20
FIRST_SENT_MAX = 160
ALLOWED_PRICES = (4.90, 5.90)
RATE_SEARCH = 0.87          # P×0.87−0.50
RATE_ADS = 0.72             # P×0.72−0.50 (Offsite Ads 15%)
FIXED = 0.50

# 2026-12-17 T-258: 이 스크립트는 두 곳에 같은 바이트로 있다.
#   작업 사본  kdp-project/tools/verify_etsy_listing.py
#   저장소 사본 repo-doking4/office/keyring/assets/kdp/verify_etsy_listing.py
# 기본 경로가 `repo-doking4/...` 로 적혀 있어 저장소 뿌리에서 그대로 돌리면 초안을 못 찾는다.
# 아래 resolve() 는 (1) 준 경로가 있으면 그대로, (2) 없으면 스크립트 위쪽에서 `office/` 가 있는
# 디렉터리(저장소 뿌리)를 찾아 `repo-doking4/` 를 떼고 붙여 본다. 검사 내용은 바뀌지 않는다.
_ROOT_CACHE = []


def repo_root():
    if _ROOT_CACHE:
        return _ROOT_CACHE[0]
    here = os.path.dirname(os.path.abspath(__file__))
    cur = here
    found = None
    while True:
        if os.path.isdir(os.path.join(cur, "office")):
            found = cur
            break
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    _ROOT_CACHE.append(found)
    return found


def resolve(path):
    """경로가 없으면 저장소 뿌리 기준으로 다시 찾는다."""
    if os.path.exists(path):
        return path
    root = repo_root()
    if root:
        rel = path[len("repo-doking4/"):] if path.startswith("repo-doking4/") else path
        cand = os.path.join(root, rel)
        if os.path.exists(cand):
            return cand
    return path

FENCE = re.compile(r"```[^\n]*\n(.*?)```", re.S)


def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def section(text, *headings):
    """heading 문자열 중 하나를 포함하는 줄부터 다음 '## ' 줄 전까지."""
    lines = text.splitlines()
    start = None
    for i, ln in enumerate(lines):
        if ln.startswith("#") and any(h in ln for h in headings):
            start = i
            break
    if start is None:
        return ""
    out = []
    for ln in lines[start + 1:]:
        if ln.startswith("## ") or (ln.startswith("### ") and out):
            break
        out.append(ln)
    return "\n".join(out)


def first_fence(chunk):
    m = FENCE.search(chunk)
    return m.group(1).strip() if m else None


def parse_draft(path):
    text = read_text(path)
    spec = {"draft": path}
    spec["title"] = first_fence(section(text, "1. 제목", "제목 (", "2. 태그" if False else "1. 제목"))
    spec["tags_raw"] = first_fence(section(text, "2. 태그"))
    spec["first_sentence"] = first_fence(section(text, "3-1", "첫 160자"))
    if spec["title"] is None or spec["tags_raw"] is None or spec["first_sentence"] is None:
        raise SystemExit("초안에서 제목/태그/첫 문장 코드블록을 찾지 못했습니다: %s" % path)

    # 태그: 쉼표 또는 줄바꿈 구분
    tags = [t.strip() for t in re.split(r"[,\n]", spec["tags_raw"]) if t.strip()]
    spec["tags"] = tags

    # 가격: | 판매가 | **`$5.90`** |
    m = re.search(r"\|\s*판매가\s*\|\s*\*\*`?\$?\s*([0-9]+\.[0-9]{2})", text)
    if not m:
        m = re.search(r"판매가[^\n]*\$([0-9]+\.[0-9]{2})", text)
    if not m:
        raise SystemExit("초안에서 판매가를 찾지 못했습니다: %s" % path)
    spec["price"] = float(m.group(1))

    # 수수료식 문구 존재
    spec["has_rate_search"] = bool(re.search(r"0\.87\s*[−\-]\s*0\.50", text))
    spec["has_rate_ads"] = bool(re.search(r"0\.72\s*[−\-]\s*0\.50", text))

    # 배포 ZIP 행: 파일명 · 바이트 · md5 · 항목 수
    spec["zip"] = parse_zip_row(text, "배포 ZIP")
    spec["listing_zip"] = parse_zip_row(text, "리스팅 이미지")
    return spec


def parse_zip_row(text, label):
    row = None
    for ln in text.splitlines():
        if ln.strip().startswith("|") and label in ln:
            row = ln
            break
    if row is None:
        return None
    name = re.search(r"`([^`]+\.zip)`", row)
    size = re.search(r"([0-9][0-9,]*)\s*B", row)
    md5 = re.search(r"\b([0-9a-f]{32})\b", row)
    count = re.search(r"\*\*(\d+)항목\*\*", row) or re.search(r"(\d+)\s*항목", row)
    return {
        "name": name.group(1) if name else None,
        "bytes": int(size.group(1).replace(",", "")) if size else None,
        "md5": md5.group(1) if md5 else None,
        "entries": int(count.group(1)) if count else None,
    }


def find_file(name, dirs):
    if not name:
        return None
    for d in dirs:
        p = os.path.join(d, name)
        if os.path.isfile(p):
            return p
    return None


def find_dir(name, dirs):
    """`listing-24` 같은 디렉터리를 asset_dirs 안에서 찾는다."""
    for d in dirs:
        if os.path.basename(os.path.normpath(d)) == name and os.path.isdir(d):
            return d
        p = os.path.join(d, name)
        if os.path.isdir(p):
            return p
    return None


def set_count_of(text):
    """제목·첫 문장에서 `24 Seamless Patterns` / `24 seamless` 의 수를 읽는다."""
    m = re.search(r"\b(\d+)\s+Seamless\s+Patterns", text or "", re.I)
    if m:
        return int(m.group(1))
    m = re.search(r"\b(\d+)\s+seamless\b", text or "", re.I)
    return int(m.group(1)) if m else None


def final_doc_for(draft_path, set_n):
    """같은 폴더의 `Etsy_<N>종_1번슬롯_최종본_*.md` (가장 최신 이름 1장)."""
    if not set_n:
        return None
    d = os.path.dirname(os.path.abspath(draft_path))
    hits = sorted(glob.glob(os.path.join(d, "Etsy_%d종_1번슬롯_최종본_*.md" % set_n)))
    return hits[-1] if hits else None


def final_doc_images(path):
    """최종본 §1 이미지 표에서 md5가 적힌 보유 이미지 (파일명, md5) 행을 읽는다."""
    out = []
    for ln in read_text(path).splitlines():
        if ".jpg" not in ln or not ln.strip().startswith("|"):
            continue
        cols = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cols) < 6:
            continue
        m_file = re.search(r"`([^`]+\.jpg)`", cols[1])
        m_md5 = re.search(r"\b([0-9a-f]{32})\b", ln)
        if m_file and m_md5:
            out.append((m_file.group(1), m_md5.group(1)))
    return out


def alt_rows_of(path):
    """최종본 §2 의 alt 표에서 (슬롯, 파일, alt, 글자수) 행을 읽는다."""
    rows = []
    in_alt = False
    for ln in read_text(path).splitlines():
        if ln.startswith("## "):
            in_alt = ("alt" in ln.lower())
            continue
        if not in_alt or not ln.strip().startswith("|") or ln.strip().startswith("| ---"):
            continue
        cols = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cols) != 5:
            continue
        if cols[0].startswith("B안"):
            continue
        if (".jpg" in cols[2]) or ("실물 컷" in cols[2]) or ("질감 접사" in cols[2]):
            rows.append({"slot": cols[0], "file": cols[2], "alt": cols[3], "shown": cols[4]})
    return rows


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def net(price, rate):
    return round(price * rate - FIXED, 3)


def verify(spec, asset_dirs, text):
    checks = []

    def add(name, ok, detail):
        checks.append({"check": name, "ok": bool(ok), "detail": detail})

    title = spec["title"]
    n = len(title)
    add("제목 길이 ≤ %d자" % TITLE_MAX, n <= TITLE_MAX, "%d자 (여유 %d자) — %s" % (n, TITLE_MAX - n, title))

    tags = spec["tags"]
    add("태그 개수 = %d" % TAG_N, len(tags) == TAG_N, "%d개" % len(tags))
    longest = max(tags, key=len) if tags else ""
    add("태그 길이 ≤ %d자" % TAG_MAX, all(len(t) <= TAG_MAX for t in tags),
        "최장 %d자 `%s`" % (len(longest), longest))
    add("태그 중복 0", len(set(t.lower() for t in tags)) == len(tags),
        "중복 %d개" % (len(tags) - len(set(t.lower() for t in tags))))

    fs = spec["first_sentence"]
    add("첫 문장 ≤ %d자" % FIRST_SENT_MAX, len(fs) <= FIRST_SENT_MAX,
        "%d자 (여유 %d자)" % (len(fs), FIRST_SENT_MAX - len(fs)))

    p = spec["price"]
    add("가격 ∈ {$4.90, $5.90}", any(abs(p - a) < 0.005 for a in ALLOWED_PRICES), "$%.2f" % p)

    add("수수료식 P×0.87−0.50 표기", spec["has_rate_search"], "검색·직접 유입")
    add("수수료식 P×0.72−0.50 표기", spec["has_rate_ads"], "Offsite Ads 15% 유입")

    for label, rate in (("검색 유입", RATE_SEARCH), ("광고 유입", RATE_ADS)):
        expect = net(p, rate)
        shown = "$%.3f" % expect
        add("%s 순액 = %s" % (label, shown), shown in text,
            "계산 %.3f · 초안에 %s %s" % (expect, shown, "있음" if shown in text else "없음"))

    # 배포 ZIP
    z = spec["zip"]
    if not z or not z.get("name"):
        add("배포 ZIP 행 파싱", False, "초안 §0 표에서 `배포 ZIP` 행의 파일명을 찾지 못함")
    else:
        path = find_file(z["name"], asset_dirs)
        add("배포 ZIP 존재", path is not None, z["name"] + (" → " + path if path else " (없음)"))
        if path:
            size = os.path.getsize(path)
            add("배포 ZIP 바이트", z["bytes"] is None or size == z["bytes"],
                "실물 %d B · 초안 %s B" % (size, z["bytes"]))
            real = md5_of(path)
            add("배포 ZIP md5", z["md5"] is None or real == z["md5"],
                "실물 %s · 초안 %s" % (real, z["md5"]))
            try:
                with zipfile.ZipFile(path) as zf:
                    bad = zf.testzip()
                    entries = len(zf.namelist())
                add("배포 ZIP testzip", bad is None, "손상 없음" if bad is None else "손상: %s" % bad)
                add("배포 ZIP 항목 수", z["entries"] is None or entries == z["entries"],
                    "실물 %d · 초안 %s" % (entries, z["entries"]))
            except Exception as e:
                add("배포 ZIP 열기", False, "%s" % e)

    # 부가: 리스팅 이미지 ZIP (exit code 영향 없음)
    extra = []
    lz = spec["listing_zip"]
    if lz and lz.get("name"):
        path = find_file(lz["name"], asset_dirs)
        if path:
            size = os.path.getsize(path)
            real = md5_of(path)
            with zipfile.ZipFile(path) as zf:
                entries = len(zf.namelist())
                bad = zf.testzip()
            ok = (bad is None and (lz["bytes"] is None or size == lz["bytes"])
                  and (lz["md5"] is None or real == lz["md5"])
                  and (lz["entries"] is None or entries == lz["entries"]))
            extra.append({"ok": ok, "detail": "%s · %d B · md5 %s · %d항목%s"
                          % (lz["name"], size, real[:8], entries, "" if ok else " (초안과 불일치)")})
        else:
            extra.append({"ok": False, "detail": "%s 없음" % lz["name"]})
    # ---- 2026-12-19 18:05 강화: 6~10번 ----
    tset = set_count_of(title)
    fset = set_count_of(fs)
    zpath = find_file(z["name"], asset_dirs) if (z and z.get("name")) else None
    png_n = None
    if zpath:
        try:
            with zipfile.ZipFile(zpath) as zf:
                png_n = len([n for n in zf.namelist() if n.lower().endswith(".png")])
        except Exception:
            png_n = None
    add("제목 세트 수 = ZIP PNG 수", tset is not None and png_n is not None and tset == png_n,
        "제목 %s · ZIP PNG %s" % (tset, png_n))
    add("첫 문장 세트 수 = ZIP PNG 수", fset is not None and png_n is not None and fset == png_n,
        "첫 문장 %s · ZIP PNG %s" % (fset, png_n))

    # 리스팅 이미지 ZIP·폴더
    lz = spec["listing_zip"]
    lzpath = find_file(lz["name"], asset_dirs) if (lz and lz.get("name")) else None
    list_dir = find_dir("listing-%s" % (tset if tset is not None else "?"), asset_dirs)
    if lzpath and _PILImage is not None:
        bad_img, n_img = [], 0
        try:
            with zipfile.ZipFile(lzpath) as zf:
                names = zf.namelist()
            for nm in names:
                n_img += 1
                src = os.path.join(list_dir, os.path.basename(nm)) if list_dir else None
                if not src or not os.path.isfile(src):
                    bad_img.append(nm + " (폴더에 없음)")
                    continue
                try:
                    with _PILImage.open(src) as im:
                        if im.size != (2000, 2000) or im.format != "JPEG":
                            bad_img.append("%s %s %s" % (nm, im.size, im.format))
                except Exception as e:
                    bad_img.append("%s 열기 실패 %s" % (nm, e))
            add("리스팅 이미지 전량 2000×2000 JPEG", not bad_img,
                "%d장 확인%s" % (n_img, "" if not bad_img else " · 결함: " + "; ".join(bad_img)[:120]))
            # ZIP ↔ 폴더 바이트 일치
            mismatch = []
            if not list_dir:
                mismatch.append("listing 폴더 없음")
            else:
                with zipfile.ZipFile(lzpath) as zf:
                    for nm in zf.namelist():
                        src = os.path.join(list_dir, os.path.basename(nm))
                        if not os.path.isfile(src) or hashlib.md5(zf.read(nm)).hexdigest() != md5_of(src):
                            mismatch.append(nm)
            add("리스팅 ZIP = 폴더 파일 일치", not mismatch,
                "%d항목%s" % (len(names), "" if not mismatch else " · 불일치: " + ", ".join(mismatch)[:120]))
        except Exception as e:
            add("리스팅 이미지 ZIP 열기", False, "%s" % e)
    else:
        add("리스팅 이미지 전량 2000×2000 JPEG", False, "리스팅 ZIP 또는 Pillow 없음")
        add("리스팅 ZIP = 폴더 파일 일치", False, "리스팅 ZIP 또는 listing 폴더 없음")

    # 최종본 alt 10슬롯
    fdoc = final_doc_for(spec["draft"], tset)
    if fdoc:
        rows = alt_rows_of(fdoc)
        longs = [r["slot"] for r in rows if not r["alt"].strip() or len(r["alt"]) > 250]
        add("최종본 alt 10슬롯", len(rows) == 10 and not longs,
            "%d행 · 최장 %d자%s" % (len(rows), max([len(r["alt"]) for r in rows] or [0]),
                                  "" if not longs else " · 초과/빈칸: " + ",".join(longs)))
    else:
        add("최종본 alt 10슬롯", False, "Etsy_%s종_1번슬롯_최종본_*.md 없음" % tset)

    # ---- 2026-12-21 18:05 강화: 11~13번 ----
    desc = first_fence(section(text, "3-2")) or ""
    fields = " \n".join([title, ", ".join(tags), fs, desc]).lower()
    banned = ["hand drawn", "hand-drawn", "ai generated", "ai-generated", "midjourney",
              "amazon", "kdp", "creative fabrica", "etsy"]
    hits = [w for w in banned if w in fields]
    add("금지 표기 0건", not hits,
        "제목·태그·첫 문장·설명" + ("" if not hits else " · 발견: " + ", ".join(hits)))

    if fdoc:
        f_imgs = final_doc_images(fdoc)
        bad_md5 = []
        for name, want in f_imgs:
            src = os.path.join(list_dir, name) if list_dir else None
            if not src or not os.path.isfile(src) or md5_of(src) != want:
                bad_md5.append(name)
        add("최종본 이미지 md5 = 실물", bool(f_imgs) and not bad_md5,
            "%d장 대조%s" % (len(f_imgs), "" if not bad_md5 else " · 불일치: " + ", ".join(bad_md5)))
        if lzpath:
            with zipfile.ZipFile(lzpath) as zf:
                znames = [os.path.basename(n) for n in zf.namelist()]
            want_names = [n for n, _m in f_imgs]
            ok = (sorted(znames) == sorted(want_names)
                  and "contact-sheet.jpg" not in znames
                  and bool(znames) and sorted(znames)[0] == "00-hero-labeled.jpg")
            add("리스팅 ZIP = 최종본 보유 이미지", ok,
                "%d항목 · 첫 항목 %s%s" % (len(znames), sorted(znames)[0] if znames else "—",
                                            "" if ok else " · 기대: " + ", ".join(sorted(want_names))))
        else:
            add("리스팅 ZIP = 최종본 보유 이미지", False, "리스팅 ZIP 없음")
    else:
        add("최종본 이미지 md5 = 실물", False, "최종본 없음")
        add("리스팅 ZIP = 최종본 보유 이미지", False, "최종본 없음")
    return checks, extra


def main():
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("drafts", nargs="*", help="검증할 초안 마크다운 (없으면 기본 2장)")
    ap.add_argument("--assets", nargs="*", default=DEFAULT_ASSETS, help="ZIP 을 찾을 디렉터리들")
    ap.add_argument("--json", dest="json_out", default="", help="결과 JSON 저장 경로")
    ap.add_argument("--md", default="", help="결과 표 마크다운 저장 경로")
    args = ap.parse_args()

    drafts = args.drafts or [p for p in (resolve(d) for d in DEFAULT_DRAFTS) if os.path.isfile(p)]
    if not drafts:
        sys.stderr.write("검증할 초안이 없습니다.\n")
        return 1

    results = []
    failed = 0
    lines = ["| 초안 | 항목 | 결과 | 값 |", "| --- | --- | --- | --- |"]
    for d in drafts:
        if not os.path.isfile(d):
            sys.stderr.write("없는 초안: %s\n" % d)
            return 1
        text = read_text(d)
        spec = parse_draft(d)
        checks, extra = verify(spec, [resolve(d) for d in args.assets], text)
        bad = [c for c in checks if not c["ok"]]
        failed += len(bad)
        results.append({"draft": d, "price": spec["price"],
                        "title_len": len(spec["title"]),
                        "tag_count": len(spec["tags"]),
                        "first_sentence_len": len(spec["first_sentence"]),
                        "checks": checks, "extra": extra,
                        "pass": len(bad) == 0})

    for r in results:
        name = os.path.basename(r["draft"])
        print("\n== %s (가격 $%.2f) ==" % (name, r["price"]))
        for c in r["checks"]:
            mark = "PASS" if c["ok"] else "FAIL"
            print("[%s] %-28s %s" % (mark, c["check"], c["detail"]))
            lines.append("| `%s` | %s | %s | %s |" % (name, c["check"], mark, c["detail"].replace("|", "/")))
        for e in r["extra"]:
            print("[%s] %-28s %s" % ("참고" if e["ok"] else "참고!", "리스팅 이미지 ZIP", e["detail"]))
            lines.append("| `%s` | 리스팅 이미지 ZIP(부가) | %s | %s |"
                         % (name, "OK" if e["ok"] else "확인", e["detail"].replace("|", "/")))
        print("→ %s (%d개 검사 중 %d개 위반)"
              % ("통과" if r["pass"] else "위반", len(r["checks"]),
                 len([c for c in r["checks"] if not c["ok"]])))

    total = sum(len(r["checks"]) for r in results)
    print("\n총 %d장 · 검사 %d개 · 위반 %d개" % (len(results), total, failed))

    if args.md:
        os.makedirs(os.path.dirname(args.md) or ".", exist_ok=True)
        with open(args.md, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n\n총 %d장 · 검사 %d개 · 위반 %d개\n"
                    % (len(results), total, failed))
    if args.json_out:
        os.makedirs(os.path.dirname(args.json_out) or ".", exist_ok=True)
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump({"drafts": results, "checks": total, "violations": failed}, f,
                      ensure_ascii=False, indent=1)

    return 0 if failed == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
