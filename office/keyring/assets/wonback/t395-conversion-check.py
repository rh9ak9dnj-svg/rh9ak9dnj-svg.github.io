#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T-395③ WonBack 계산기 → 제휴 블록/CTA 노출 1회 읽기 전용 점검 (공개 수정 0).

라이브 https://rh9ak9dnj-svg.github.io/ 를 Playwright Chromium 으로 열어
  - 계산기에 ₩50,000 입력 → 결과(환급·VAT·rate)·결과 카드 CTA(복사 버튼) 상태
  - #arrival(Klook 3) · #stay(Trip.com 2) 제휴 블록의 보임/위치(계산기 끝에서 px·화면 수·문서 %)
  - 제휴 링크 5개의 href/target/rel 상태
를 잰다. 클릭·저장·수정 없음(읽기 전용).
"""
import asyncio, json, os, sys
os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.verify/sysroot/usr/lib/x86_64-linux-gnu:/workspace/.verify/sysroot/lib/x86_64-linux-gnu")
from playwright.async_api import async_playwright

CHROME = "/workspace/.verify/browsers/chromium-1148/chrome-linux/chrome"
URL = "https://rh9ak9dnj-svg.github.io/"

JS = r"""
() => {
  const doc = document.documentElement;
  const H = doc.scrollHeight, W = doc.clientWidth;
  const box = (el) => { if (!el) return null; const r = el.getBoundingClientRect(); return {top: Math.round(r.top + window.scrollY), bottom: Math.round(r.bottom + window.scrollY), left: Math.round(r.left), width: Math.round(r.width), height: Math.round(r.height)}; };
  const vis = (el) => { if (!el) return null; const cs = getComputedStyle(el); const r = el.getBoundingClientRect(); return {display: cs.display, visibility: cs.visibility, opacity: cs.opacity, w: Math.round(r.width), h: Math.round(r.height), shown: cs.display !== 'none' && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0 && r.width > 0 && r.height > 0}; };
  const calc = document.getElementById('calc');
  const results = document.querySelector('#calc .results');
  const arrival = document.getElementById('arrival');
  const stay = document.getElementById('stay');
  const strip = document.querySelector('.tool-strip');
  const links = [...document.querySelectorAll('.partner-block a.partner-card')].map(a => ({
    block: a.closest('.partner-block').id,
    text: (a.querySelector('h3') || {}).innerText || '',
    go: (a.querySelector('.go') || {}).innerText || '',
    href: a.getAttribute('href'),
    target: a.getAttribute('target'),
    rel: a.getAttribute('rel'),
    top: Math.round(a.getBoundingClientRect().top + window.scrollY),
  }));
  const calcLinks = calc ? [...calc.querySelectorAll('a')].map(a => ({href: a.getAttribute('href'), text: a.innerText})) : [];
  return {
    url: location.href, docH: H, docW: W, docWOverflow: doc.scrollWidth - doc.clientWidth,
    calc: box(calc), results: box(results), arrival: box(arrival), stay: box(stay), strip: box(strip),
    calcVis: vis(calc), arrivalVis: vis(arrival), stayVis: vis(stay),
    calcLinks, links,
    total: (document.getElementById('total-refund') || {}).innerText,
    usd: (document.getElementById('total-usd') || {}).innerText,
    paid: (document.getElementById('stat-paid') || {}).innerText,
    vat: (document.getElementById('stat-vat') || {}).innerText,
    rate: (document.getElementById('stat-rate') || {}).innerText,
    copyDisabled: (document.getElementById('copy-summary') || {}).disabled,
    copyText: (document.getElementById('copy-summary') || {}).innerText,
    copyBox: box(document.getElementById('copy-summary')),
    headings: [...document.querySelectorAll('main h1, main h2')].map(h => (h.innerText || '').slice(0, 60)),
    adSlots: [...document.querySelectorAll('.ad-slot')].length,
    partnerBlocks: document.querySelectorAll('.partner-block').length,
  };
}
"""

async def run(width, height, shot_prefix):
    out = {"viewport": f"{width}x{height}"}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        ctx = await b.new_context(viewport={"width": width, "height": height})
        pg = await ctx.new_page()
        resp = await pg.goto(URL, wait_until="load", timeout=60000)
        out["status"] = resp.status if resp else None
        await pg.wait_for_timeout(500)
        before = await pg.evaluate(JS)
        out["before"] = {
            "total": before["total"], "rate": before["rate"], "copyDisabled": before["copyDisabled"],
            "docH": before["docH"],
        }
        # 첫 영수증 입력창에 ₩50,000 입력 (계산기 입력)
        first_input = pg.locator("#receipts input").first
        await first_input.fill("50000")
        await pg.dispatch_event("#receipts input >> nth=0", "input")
        await pg.wait_for_timeout(400)
        after = await pg.evaluate(JS)
        out["after"] = after
        # 스크린샷: 입력 직후 결과가 보이는 화면
        await pg.evaluate("document.getElementById('calc').scrollIntoView()")
        await pg.wait_for_timeout(200)
        await pg.screenshot(path=shot_prefix + "-calc.png")
        # #arrival 이 보이는 첫 화면
        await pg.evaluate("document.getElementById('arrival').scrollIntoView()")
        await pg.wait_for_timeout(200)
        await pg.screenshot(path=shot_prefix + "-arrival.png")
        await b.close()
    return out

async def main():
    res = {}
    res["desktop"] = await run(1280, 800, "/workspace/rh9ak9dnj-svg.github.io/office/keyring/assets/wonback/t395-conversion-desktop-2026-12-31")
    res["mobile"] = await run(375, 800, "/workspace/rh9ak9dnj-svg.github.io/office/keyring/assets/wonback/t395-conversion-mobile-2026-12-31")
    print(json.dumps(res, ensure_ascii=False, indent=1))

asyncio.run(main())
