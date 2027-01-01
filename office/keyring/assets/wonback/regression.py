#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""WonBack 회귀 점검 (2026-12-15 신설 · T-224).

왜 만들었나
-----------
12-14 회차까지 WonBack 확인을 회차마다 손으로 했다. 도킹1이 라이브에서 md5·320px
넘침·₩10,900 경계 안내를 직접 재고, 도킹3이 200% 텍스트 넘침(86px → 0px)과
climate-card.html 의 남은 30px 을 눈으로 확인하는 식이었다. 손 확인은 빠뜨리거나
숫자를 잘못 옮겨 적기 쉬워서, 세 경우를 한 번에 재는 스크립트로 고정한다.

검사 항목 (모두 통과해야 종료 코드 0)
------------------------------------
C1  320px 정상 텍스트  — index.html · climate-card.html 가로 넘침 0px
C2  320px 텍스트 200%  — 두 페이지 가로 넘침 0px (12-14 잔여 30px 를 닫은 값)
                          참고로 360·390px @200% 도 함께 출력한다(판정에는 320 만 쓴다)
C3  세금 환급 경계     — index.html 에서
                          5,999,999원 → 환급 ₩480,000 + '₩6,000,000'·'₩10,900' 안내
                          6,000,000원 → 환급 ₩490,900 + 안내 사라짐
C4  FAQ 구조화 데이터  — index.html · climate-card.html 의 FAQPage JSON-LD 가
                          각 페이지 화면 FAQ 9문항과 같은 질문·같은 답을 담고 있다
                          (화면 문구는 바꾸지 않는다)
C5  표 내부 가로 넘침 0 — 두 페이지 모든 <table> 을 320px·100% 와 320px·200% 에서 재어
                          보이는 상자(.table-wrap)보다 표가 넓어지지 않았는지 본다 (≤ 1px)
                          (T-239 · 12-15 18:30 검수: 표 안에서만 145~380px 가로 스크롤,
                          100% 에서도 8~44px — 문서 전체 넘침은 0 이라 C1·C2 로는 안 잡혔다.)
                          주의: 표 자신의 scrollWidth-clientWidth 만 보면 0 이 나온다(표는 자기
                          내용만큼 넓어진 채 clientWidth=scrollWidth). 그래서 '표 폭 - 상자 폭'과
                          '상자 scrollWidth-clientWidth' 를 함께 재고, 셋 중 큰 값을 판정에 쓴다.
C8  기준·최소 미달 케이스 — index.html 계산기에서 (2026-12-26 신설 · T-351③)
                          ₩50,000 → 환급 ₩3,000 · VAT inside ₩4,545 · Your rate 6.0% · 다음 구간 팁
                          'Spend ₩25,000 more on this receipt (₩75,000) and the refund becomes
                          ₩5,000 (+₩2,000).'
                          ₩14,900 → 환급 ₩0 · 0.0% · 'Below the KRW 15,000 minimum for one receipt.'
                          (12-26 10:10 라이브 실측을 고정한 값. C3 의 5,999,999·6,000,000 경계와
                          C6·C7 의 동률·복사 옆에 일상 금액 기준선이 비어 있던 사각을 망는다.)
C9  404 깊은 경로        — 라이브 전용 (2026-12-28 신설)
                          https://rh9ak9dnj-svg.github.io/nope/deep-page-check → HTTP 404 +
                          'Page not found' + stylesheet href 가 / 로 시작·실제 로드 +
                          'Go to the tax refund calculator' 버튼이 /index.html#calc 로 이동.
                          (전에는 상대 경로라 CSS·버튼 모두 /nope/deep-page-check/ 아래로 다시 404.)
C10 retainer-floor 엣지 — 마진 0%·할인 0% 에서 남는 이익·Verdict 가 'NaN% of the profit'
                          (2026-12-30 신설), cost 1e308·hours 0.0001 에서 gapPct 'Infinity%'.
                          셋 다 '—' 또는 유한한 값이어야 하고, 기본값 계산($139.52·95%)은 그대로.
C11 60일 초과 복사 문구 — 90일을 넣으면 엔진은 60일까지만 계산하고 화면은 "first 60 days only"
                          안내를 띄우는데, 복사 문구는 "60 days, about …" 로 적고 안내가 없었다.
                          "First 60 of 90 days" · "Note: you entered 90 days" · "× 8" 묶음 확인.

사용법
------
    python3 office/keyring/assets/wonback/regression.py              # 라이브 URL
    python3 office/keyring/assets/wonback/regression.py --local      # 저장소 파일(file://)
    python3 office/keyring/assets/wonback/regression.py --json out.json

브라우저: Playwright 의 Chromium 을 쓴다. PATH 의 chromium 계열 실행 파일, 없으면
Playwright 기본 설치본을 찾고, 그래도 없으면 WONBACK_CHROME=<실행 파일 경로> 로 지정한다.
(이 작업 환경처럼 공유 라이브러리가 따로 있는 곳은 LD_LIBRARY_PATH 도 함께 넘긴다.)

이 작업 환경에서 실제로 통과한 명령 (2026-12-18 실측 — 그냥 실행하면
`libnspr4.so: cannot open shared object file` 로 죽는다):

    WONBACK_CHROME=/workspace/.verify/browsers/chromium-1148/chrome-linux/chrome \
    LD_LIBRARY_PATH=/workspace/.verify/sysroot/usr/lib/x86_64-linux-gnu:/workspace/.verify/sysroot/lib/x86_64-linux-gnu \
    python3 office/keyring/assets/wonback/regression.py

결과: 12/12 통과(320px·200% 넘침 0px, 표 내부 0px, 환급 경계 5,999,999→₩480,000 /
6,000,000→₩490,900, FAQPage 9문항).

종료 코드: 0 = 전부 통과, 1 = 실패 있음, 2 = 브라우저를 찾지 못함

'텍스트 200%' 재현: 브라우저·OS 의 큰 글씨 설정을 흉내 내어 html 의 기준 글자 크기를
16px → 32px 로 올린다(12-14 회차에 라이브를 잴 때 쓴 방법과 같다).
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import sys

LIVE = "https://rh9ak9dnj-svg.github.io/"
HERE = os.path.dirname(os.path.abspath(__file__))
# office/keyring/assets/wonback/regression.py → 저장소 루트는 세 단계 위
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))

WIDTH = 320
TEXT200 = "32px"
REFUND_AT_5999999 = "₩480,000"
REFUND_AT_6000000 = "₩490,900"


def find_chrome():
    env = os.environ.get("WONBACK_CHROME")
    if env and os.path.exists(env):
        return env
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable"):
        path = shutil.which(name)
        if path:
            return path
    # playwright 기본 설치본
    for base in (
        os.environ.get("PLAYWRIGHT_BROWSERS_PATH"),
        os.path.expanduser("~/.cache/ms-playwright"),
        os.path.join(os.environ.get("HOME", ""), ".cache", "ms-playwright"),
    ):
        if not base or not os.path.isdir(base):
            continue
        for entry in sorted(os.listdir(base), reverse=True):
            for rel in (
                "chrome-linux/headless_shell",
                "chrome-headless-shell-linux64/chrome-headless-shell",
                "chrome-linux/chrome",
            ):
                cand = os.path.join(base, entry, rel)
                if os.path.exists(cand):
                    return cand
    return None


OVERFLOW_JS = """() => {
  const de = document.documentElement;
  return { over: de.scrollWidth - de.clientWidth, vw: de.clientWidth, sw: de.scrollWidth };
}"""

# 표 하나하나를 보이는 상자와 비교한다 — 표가 상자 밖으로 나간 양, 상자 자신의 스크롤,
# 표 내부 스크롤 중 가장 큰 값이 그 표의 '가로 넘침'이다.
TABLES_JS = """() => {
  const out = [];
  document.querySelectorAll('table').forEach((t, i) => {
    const wrap = t.closest('.table-wrap');
    const rect = t.getBoundingClientRect();
    const wcw = wrap ? wrap.clientWidth : t.clientWidth;
    const inner = Math.max(0, t.scrollWidth - t.clientWidth);
    const outside = wrap ? Math.max(0, Math.round(rect.width) - wcw, wrap.scrollWidth - wcw) : 0;
    out.push({ i: i, mode: getComputedStyle(t).display, cols: t.tHead && t.tHead.rows[0] ? t.tHead.rows[0].cells.length : 0,
               wrap: wcw, table: Math.round(rect.width), inner: inner, outside: outside });
  });
  return out;
}"""


def measure(page, url, width, text200):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto(url, wait_until="load")
    page.wait_for_timeout(250)
    if text200:
        page.evaluate("(px) => { document.documentElement.style.fontSize = px; }", TEXT200)
        page.wait_for_timeout(200)
    return page.evaluate(OVERFLOW_JS)


def measure_tables(page, url, width, text200):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto(url, wait_until="load")
    page.wait_for_timeout(250)
    if text200:
        page.evaluate("(px) => { document.documentElement.style.fontSize = px; }", TEXT200)
        page.wait_for_timeout(200)
    return page.evaluate(TABLES_JS)


def read_refund(page, amount):
    """한 영수증 금액을 넣고 (환급 표시, 안내문) 을 읽는다."""
    field = '#receipts input[aria-label^="Amount on receipt 1"]'
    page.fill(field, "")
    page.fill(field, "{:,}".format(amount))
    page.wait_for_timeout(150)
    total = page.inner_text("#total-refund").strip()
    tips = page.eval_on_selector_all(
        "#breakdown .tip", "els => els.map(e => e.textContent.trim())"
    )
    return total, " ".join(tips)


def clean_html(text):
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def visible_faq(markup):
    """화면 <details> 중 FAQ 만 — 요금표 표(table)를 담은 첫 details 는 제외한다."""
    out = []
    for q, a in re.findall(r"<summary>(.*?)</summary>\s*(.*?)\s*</details>", markup, re.S):
        if "<table" in a:
            continue
        out.append((clean_html(q), clean_html(a)))
    return out


def check_faq(markup):
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', markup, re.S)
    faq = None
    for raw in blocks:
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            return False, "JSON-LD 가 JSON 으로 읽히지 않습니다: %s" % exc
        nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
        for node in nodes:
            if node.get("@type") == "FAQPage":
                faq = node
    if not faq:
        return False, "FAQPage JSON-LD 가 없습니다"
    items = faq.get("mainEntity") or []
    page_items = visible_faq(markup)
    if len(items) != 9:
        return False, "FAQPage 문항이 %d개입니다(화면 FAQ 9개와 달라야 할 이유 없음)" % len(items)
    if len(page_items) != len(items):
        return False, "화면 FAQ %d개 / JSON-LD %d개로 개수가 다릅니다" % (len(page_items), len(items))
    for i, ((q, a), item) in enumerate(zip(page_items, items), start=1):
        name = (item.get("name") or "").strip()
        answer = clean_html(item.get("acceptedAnswer", {}).get("text") or "")
        if name != q:
            return False, "%d번 질문이 다릅니다 — 화면: %r / JSON-LD: %r" % (i, q[:60], name[:60])
        if answer != a:
            return False, "%d번 답이 다릅니다 — 화면: %r / JSON-LD: %r" % (i, a[:60], answer[:60])
    return True, "FAQPage 9문항이 화면 FAQ 와 일치"


def main():
    ap = argparse.ArgumentParser(description="WonBack 회귀 점검 (320px / 텍스트 200% / 표 내부 넘침 / 환급 경계)")
    ap.add_argument("--local", action="store_true", help="라이브 대신 저장소 파일(file://)로 잰다")
    ap.add_argument("--url", default=LIVE, help="기준 URL (기본 %s)" % LIVE)
    ap.add_argument("--json", dest="json_out", help="결과를 JSON 으로 저장할 경로")
    args = ap.parse_args()

    if args.local:
        root_url = "file://" + REPO
        index_url = os.path.join(root_url, "index.html")
        climate_url = os.path.join(root_url, "climate-card.html")
    else:
        base = args.url if args.url.endswith("/") else args.url + "/"
        root_url = base
        index_url = base
        climate_url = base + "climate-card.html"

    chrome = find_chrome()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("✗ playwright 가 없습니다 — pip install playwright", file=sys.stderr)
        return 2
    if not chrome:
        print("✗ Chromium 실행 파일을 찾지 못했습니다 — WONBACK_CHROME 로 지정하세요", file=sys.stderr)
        return 2

    rows, fails = [], []

    def record(name, ok, detail):
        rows.append({"check": name, "ok": ok, "detail": detail})
        if not ok:
            fails.append("%s — %s" % (name, detail))

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
        page = browser.new_page()

        # C1 · 320px 정상 텍스트
        for label, url in (("index", index_url), ("climate-card", climate_url)):
            r = measure(page, url, WIDTH, False)
            record("C1 %s @320px" % label, r["over"] <= 0, "%dpx 넘침 (clientWidth %d)" % (r["over"], r["vw"]))

        # C2 · 320px 텍스트 200% (+ 360·390 참고값)
        for label, url in (("index", index_url), ("climate-card", climate_url)):
            r = measure(page, url, WIDTH, True)
            record("C2 %s @320px 200%%" % label, r["over"] <= 0, "%dpx 넘침 (clientWidth %d)" % (r["over"], r["vw"]))
            for w in (360, 390):
                rr = measure(page, url, w, True)
                rows.append({"check": "참고 %s @%dpx 200%%" % (label, w), "ok": rr["over"] <= 0,
                             "detail": "%dpx 넘침" % rr["over"]})

        # C3 · 환급 경계 (index.html)
        page.set_viewport_size({"width": WIDTH, "height": 900})
        page.goto(index_url, wait_until="load")
        page.wait_for_timeout(250)
        check_browser_boundary(page, record)

        # C4 · FAQ 구조화 데이터 (두 페이지 모두)
        for label, url in (("index", index_url), ("climate-card", climate_url)):
            markup = fetch_markup(url)
            ok, detail = check_faq(markup) if markup else (False, "HTML 을 읽지 못했습니다")
            record("C4 %s FAQPage JSON-LD" % label, ok, detail)

        # C5 · 표 내부 가로 넘침 0 (T-239)
        for label, url in (("index", index_url), ("climate-card", climate_url)):
            for text200 in (False, True):
                rows_t = measure_tables(page, url, WIDTH, text200)
                worst = max([max(r["inner"], r["outside"]) for r in rows_t] + [0])
                modes = {r["mode"] for r in rows_t}
                mode = "표" if modes == {"table"} else ("1열 카드" if modes == {"block"} else "혼합")
                detail = "%d개 표 · 최대 %dpx · %s" % (len(rows_t), worst, mode)
                if worst > 1:
                    detail += " · " + ", ".join(
                        "#%d(표 %dpx/상자 %dpx)" % (r["i"], r["table"], r["wrap"])
                        for r in rows_t if max(r["inner"], r["outside"]) > 1)
                record("C5 %s @320px%s" % (label, " 200%" if text200 else ""), worst <= 1, detail)

        # C6 · 계산기 동률 안내 + 할증 문구 (2026-12-22)
        check_calculator_tie(page, climate_url, record)
        markup = fetch_markup(climate_url)
        note_ok = "add 3%" in (markup or "") and "add 29%" in (markup or "") and "Add 30% to the count" not in (markup or "")
        record("C6 break-even note", note_ok, "시내버스 3% · 마을버스 29% (옛 'Add 30%' 문구 없음)" if note_ok else "할증 문구가 아직 옛 값입니다")

        # C7 · 복사 문구 (2026-12-24) — 패스가 더 싼 조합이 없는 흔한 경우에 "Cheaper paying per ride by ₩0"
        check_calculator_copy(page, climate_url, record)

        # C8 · 기준·최소 미달 케이스 (2026-12-26) — T-351③ 라이브 실측을 고정
        check_calculator_reference(page, index_url, record)

        # C9 · 404 페이지 깊은 경로 (2026-12-28) — GitHub Pages 는 없는 경로 어느 깊이에서든
        # 404.html 을 그대로 준다. 상대 경로였을 때 /nope/deep-page-check 의 CSS·버튼이 404 였다.
        if not args.local:
            check_404_nested(page, root_url, record)

        # C10 · retainer-floor 엣지 입력 (2026-12-30) — 마진 0%·할인 0% 가 0/0 → "NaN% of the profit",
        # cost/hours 극단값은 gapPct "Infinity%". 계산기 패널에 숫자 대신 NaN·Infinity 가 새던 것.
        check_retainer_edges(page, record)

        browser.close()

    passed = len([r for r in rows if r["ok"] and not r["check"].startswith("참고")])
    total = len([r for r in rows if not r["check"].startswith("참고")])
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as fh:
            json.dump({"ok": not fails, "rows": rows}, fh, ensure_ascii=False, indent=1)

    for row in rows:
        mark = "✓" if row["ok"] else "✗"
        print("%s %-28s %s" % (mark, row["check"], row["detail"]))
    if fails:
        print("✗ 실패 %d건: %s" % (len(fails), " / ".join(fails)))
        return 1
    print("✓ WonBack 회귀 %d/%d 통과 — 320px 넘침 0px · 텍스트 200%% 넘침 0px · 표 내부 넘침 0px · 환급 경계 5,999,999→%s / 6,000,000→%s · FAQPage 9문항"
          % (passed, total, REFUND_AT_5999999, REFUND_AT_6000000))
    return 0


def check_retainer_edges(page, record):
    """retainer-floor 계산기가 숫자 대신 NaN·Infinity 를 찍지 않는지 (2026-12-30 신설).

    라이브 2026-12-30 11:53 KST 실측: 마진 0%·할인 0% 로 두면 남는 이익 칸은 "—" 인데
    바로 아래 Verdict 가 "NaN% of the profit" 이었다(0/0). cost 1e308·hours 0.0001 에서는
    "Left on the table this year" 가 "Infinity%" 였다. 방문자가 한 번 잘못 건드리면 보이는 자리다.
    """
    url = "https://rh9ak9dnj-svg.github.io/retainer-floor/"
    page.set_viewport_size({"width": WIDTH + 55, "height": 1000})
    page.goto(url, wait_until="load")
    page.wait_for_timeout(250)
    page.fill("#dmargin", "0")
    page.fill("#disc", "0")
    page.wait_for_timeout(200)
    removed = page.inner_text("#removedOut").strip()
    verdict = page.inner_text("#verdictOut").strip()
    zero_ok = removed == "—" and verdict == "—"
    record(
        "C10 retainer 마진 0%%·할인 0%%",
        zero_ok,
        "남는 이익 %r · Verdict %r (기대 ‘—’)" % (removed, verdict),
    )

    page.goto(url, wait_until="load")
    page.wait_for_timeout(200)
    page.fill("#cost", "1e308")
    page.fill("#hours", "0.0001")
    page.wait_for_timeout(200)
    gap_pct = page.inner_text("#gapPctOut").strip()
    huge_ok = "Infinity" not in gap_pct and "NaN" not in gap_pct
    record(
        "C10 retainer 극단 비용·시간",
        huge_ok,
        "Left on the table %r (NaN·Infinity 없어야 함)" % gap_pct,
    )

    # 정상 입력은 그대로 계산되어야 한다(가드를 넣다 값을 망가뜨리지 않았는지).
    page.goto(url, wait_until="load")
    page.wait_for_timeout(250)
    floor = page.inner_text("#floorOut").strip()
    verdict_default = page.inner_text("#verdictOut").strip()
    baseline_ok = floor == "$139.52" and verdict_default == "95% of the profit, gone"
    record(
        "C10 retainer 기본값 그대로",
        baseline_ok,
        "floor %s · Verdict %r" % (floor, verdict_default),
    )


def check_404_nested(page, root_url, record):
    """404 페이지가 깊은 없는 경로에서도 스타일·링크가 맞는지 (2026-12-28 신설).

    GitHub Pages 는 /nope/deep-page-check 같은 경로에도 404.html 을 그대로 내보낸다.
    12-28 전 404.html 은 href="assets/styles.css"·href="index.html#calc" 같은
    상대 경로여서 CSS 는 /nope/assets/styles.css 를 404 로 받고,
    'Go to the tax refund calculator' 버튼도 /nope/deep-page-check/index.html 로 다시 404 였다.
    이제 / 로 시작하는 절대 경로여야 한다.
    """
    url = root_url.rstrip("/") + "/nope/deep-page-check"
    page.set_viewport_size({"width": WIDTH + 55, "height": 900})
    resp = page.goto(url, wait_until="load")
    status = resp.status if resp else 0
    title = page.title()
    css_root = page.eval_on_selector_all(
        "link[rel=stylesheet]",
        "els => els.length > 0 && els.every(e => (e.getAttribute('href') || '').startsWith('/'))",
    )
    css_loaded = page.evaluate(
        "() => [...document.styleSheets].some(s => { try { return s.cssRules.length > 0 } catch (e) { return false } })"
    )
    page.click("a.btn-primary")
    page.wait_for_load_state("load")
    landed = page.url
    ok = (
        status == 404
        and "Page not found" in title
        and css_root
        and css_loaded
        and landed.endswith("/index.html#calc")
        and "Korea Tax Refund Calculator" in page.title()
    )
    record(
        "C9 404 깊은 경로 링크",
        ok,
        "HTTP %s · CSS %s/%s · 버튼 → %s"
        % (status, "root" if css_root else "relative", "loaded" if css_loaded else "missing", landed),
    )
    page.goto(root_url, wait_until="load")


def check_calculator_tie(page, url, record):
    """동률(같은 금액) 안내 — 5일·2회·시내버스 ₩1,500·이미 T-money 보유 → 5일권 ₩15,000 = rides ₩15,000.

    12-22 전에는 이 동률에서 "T-money is cheaper by ₩0" + "Pay per ride instead" +
    "A pass still leaves you paying for some days…" 가 뜼고, 복사 문구도 "Cheaper paying per ride by ₩0" 이었다.
    """
    page.set_viewport_size({"width": WIDTH + 55, "height": 900})
    page.goto(url, wait_until="load")
    page.wait_for_timeout(250)
    page.fill("#days", "5")
    page.fill("#trips", "2")
    page.select_option("#fare", "1500")
    page.select_option("#climate-card", "mobile")
    page.select_option("#tmoney-card", "have")
    page.wait_for_timeout(200)
    verdict = page.inner_text("#verdict").strip()
    label = page.inner_text("#save-label").strip()
    amount = page.inner_text("#save-amount").strip()
    note = page.inner_text("#verdict-note").strip()
    ok = verdict == "Either way costs the same" and label == "Same price either way" and amount == "₩0" and "same total" in note
    record("C6 계산기 동률 안내", ok, "%s · %s %s · %s" % (verdict, label, amount, note[:70]))


def check_calculator_copy(page, url, record):
    """복사 문구가 화면과 같은 말을 하는지 — 2026-12-24 신설.

    T-money 카드를 이미 쓰는 경우(“have”·“contactless”)에 패스가 더 싼 조합이 없으면
    difference=0·passDays=0 인데, 화면은 "Skip the pass — pay per ride" 로 맞고
    복사 문구만 "Cheaper paying per ride by ₩0" 로 나갔다(3일·하루 1회·지하철 ₩1,550).
    패스가 섞인 동률(5일·2회·시내버스 ₩1,500)의 "Same total …" 도 함께 확인한다.
    """
    page.add_init_script(
        "Object.defineProperty(navigator, 'clipboard', { value: { writeText: function(t){"
        " window.__copied = t; return Promise.resolve(); } }, configurable: true });"
    )
    page.set_viewport_size({"width": WIDTH + 55, "height": 900})
    page.goto(url, wait_until="load")
    page.wait_for_timeout(250)

    def copied_for(days, trips, fare, tmoney):
        page.fill("#days", days)
        page.fill("#trips", trips)
        page.select_option("#fare", fare)
        page.select_option("#tmoney-card", tmoney)
        page.select_option("#climate-card", "mobile")
        page.wait_for_timeout(120)
        page.evaluate("window.__copied = ''")
        page.click("#copy-plan")
        page.wait_for_timeout(120)
        return page.evaluate("window.__copied || ''")

    text = copied_for("3", "1", "1550", "have")
    last = text.split("\n")[-2] if text else ""
    ok = "No pass is cheaper at this ride count" in last and "by \u20a90" not in text
    record("C7 복사 문구 (패스 없음)", ok, ("%s" % last)[:80] if ok else "복사 문구: %r" % last[:80])

    text = copied_for("5", "2", "1500", "have")
    last = text.split("\n")[-2] if text else ""
    ok = last.startswith("Same total with the Climate Card or paying per ride")
    record("C7 복사 문구 (동률)", ok, ("%s" % last)[:80] if ok else "복사 문구: %r" % last[:80])

    # C11 — 60일 초과 복사 문구 (2027-01-01 신설)
    # 엔진은 MAX_DAYS(60)까지만 계산하고 화면은 "Your stay is 90 days. The prices above
    # cover the first 60 days only …" 안내를 띄우는데, 복사 문구는 둘째 줄에 "60 days, about …"
    # 이라고 적어 90일치인 척했고 안내 문장도 없었다(라이브 90일·3회 실측). 또 같은 7일권
    # 8장을 화면은 "× 8" 로 묶는데 복사문은 같은 줄 8번을 나열했다.
    text = copied_for("90", "3", "1550", "have")
    first = text.split("\n")[1] if text else ""
    ok = (
        first.startswith("First 60 of 90 days,")
        and "Note: you entered 90 days" in text
        and "prices cover the first 60 days only" in text
        and "60 days, about" not in text
        and "7-day Climate Card \u00d7 8" in text
    )
    record("C11 60일 초과 복사 문구", ok, first[:80] if ok else "복사 문구 둘째 줄: %r" % first[:80])


def check_calculator_reference(page, index_url, record):
    """기준 ₩50,000 과 최소 미달 ₩14,900 — 2026-12-26 T-351③ 라이브 실측을 고정한다.

    C3 은 5,999,999·6,000,000 경계만, C6·C7 은 동률과 복사 문구만 본다. 가장 흔한
    일상 금액(₩50,000)의 환급액·VAT·실효율과, ₩15,000 미만에서 환급 0 안내가
    나오는지는 어느 검사에도 없었다.
    """
    page.set_viewport_size({"width": WIDTH + 55, "height": 900})
    page.goto(index_url, wait_until="load")
    page.wait_for_timeout(250)
    field = '#receipts input[aria-label^="Amount on receipt 1"]'

    page.fill(field, "")
    page.fill(field, "50,000")
    page.wait_for_timeout(150)
    total = page.inner_text("#total-refund").strip()
    vat = page.inner_text("#stat-vat").strip()
    rate = page.inner_text("#stat-rate").strip()
    tip = " ".join(
        page.eval_on_selector_all("#breakdown .tip", "els => els.map(e => e.textContent.trim())")
    )
    ok = (
        total == "₩3,000"
        and vat == "₩4,545"
        and rate == "6.0%"
        and "Spend ₩25,000 more on this receipt (₩75,000)" in tip
        and "₩5,000 (+₩2,000)" in tip
    )
    record(
        "C8 기준 ₩50,000",
        ok,
        "환급 %s · VAT %s · 요율 %s · 팁 %s" % (total, vat, rate, "있음" if tip else "없음"),
    )

    page.fill(field, "")
    page.fill(field, "14,900")
    page.wait_for_timeout(150)
    total = page.inner_text("#total-refund").strip()
    rate = page.inner_text("#stat-rate").strip()
    breakdown = page.inner_text("#breakdown")
    ok = (
        total == "₩0"
        and rate == "0.0%"
        and "Below the KRW 15,000 minimum for one receipt." in breakdown
    )
    record(
        "C8 최소 미달 ₩14,900",
        ok,
        "환급 %s · 요율 %s · 안내 %s" % (total, rate, "있음" if "Below the KRW 15,000" in breakdown else "없음"),
    )


def check_browser_boundary(page, record):
    """5,999,999 → ₩480,000 + ₩10,900 안내 / 6,000,000 → ₩490,900 + 안내 없음."""
    for amount, want_refund in ((5999999, REFUND_AT_5999999), (6000000, REFUND_AT_6000000)):
        total, tip = read_refund(page, amount)
        label = "C3 경계 %s" % "{:,}".format(amount)
        if total != want_refund:
            record(label, False, "환급 %r (기대 %r)" % (total, want_refund))
            continue
        if amount == 5999999:
            ok = "₩10,900" in tip and "₩6,000,000" in tip
            record(label, ok, "환급 %s · 안내 %s" % (total, ("‘₩10,900’ 포함" if ok else "‘₩10,900’ 없음: %r" % tip[:80])))
        else:
            ok = not tip
            record(label, ok, "환급 %s · 안내 %s" % (total, ("없음" if ok else "남아 있음: %r" % tip[:80])))


def fetch_markup(url):
    """JSON-LD·FAQ 검사용 HTML — 브라우저가 이미 받은 것과 같은 응답을 쓴다."""
    import urllib.request

    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            return resp.read().decode("utf-8", "replace")
    except Exception as exc:  # noqa: BLE001 - 실패 사유를 그대로 보여 준다
        print("  (HTML 조회 실패: %s)" % exc, file=sys.stderr)
        return ""


if __name__ == "__main__":
    sys.exit(main())
