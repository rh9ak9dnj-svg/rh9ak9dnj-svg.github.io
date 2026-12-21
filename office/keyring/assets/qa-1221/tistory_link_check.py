#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""티스토리 「생활의 기술」 링크 전수 검사기 (2026-12-21 신설 · 2일 주기 업데이트).

왜 만들었나
-----------
2026-12-21 07:28 Google Search Console 에서 '찾을 수 없음(404) 일부 미해결' 알림이 왔다.
공개 사이트를 직접 크롤링해 보니 404 는 두 곳에서 나왔다.
  ① 공개 글 3편(16·31·52)의 내부 링크가 글 49 의 옛 slug(...잠금-대비)를 가리킴 — 실제 slug 는 ...잠김-대비.
  ② 스킨 사이드바 랜덤 태그 위젯(<s_random_tags>)이 공개 글이 없는 태그 17개를 36편 전부에 링크.
발행 전 검사기(tistory_lint_1215.py)는 본문만 보고 내부 링크·태그가 200 인지 보지 않았다.
이 검사기는 사이트맵의 모든 URL 과 공개 글 본문의 내부 링크(태그·카테고리 포함)를 직접 열어
404 를 찾는다. 배포·보강·제목 변경 뒤에 돌린다.

사용법
------
    python3 analysis/tistory_link_check.py                       # 기본(라이브)
    python3 analysis/tistory_link_check.py --json out.json       # 결과 JSON 저장
    python3 analysis/tistory_link_check.py --base https://daily-saving-note.tistory.com

종료 코드: 0 = 200 아닌 링크 없음, 2 = 404/오류 링크 있음, 1 = 입력 오류
"""
from __future__ import annotations

import html
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://daily-saving-note.tistory.com"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "ko-KR,ko;q=0.9"})
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
        return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception:
        return -1, b""


def main(argv):
    base = BASE
    out_json = None
    if "--base" in argv:
        base = argv[argv.index("--base") + 1].rstrip("/")
    if "--json" in argv:
        out_json = argv[argv.index("--json") + 1]

    st, data = fetch(base + "/sitemap.xml")
    if st != 200:
        print("사이트맵을 읽지 못했습니다:", st, base + "/sitemap.xml")
        return 1
    import re
    sitemap_urls = re.findall(r"<loc>(.*?)</loc>", data.decode("utf-8", "ignore"))

    results = []
    links = {}
    for u in sitemap_urls:
        st, body = fetch(u)
        results.append({"url": u, "status": st})
        if "/entry/" in u and st == 200:
            page = body.decode("utf-8", "ignore")
            for h in re.findall(r'href=["\']([^"\']+)["\']', page):
                full = urllib.parse.urljoin(base, html.unescape(h))
                if full.startswith(base) and "/manage" not in full:
                    links.setdefault(full.split("#")[0], set()).add(u)
        time.sleep(0.15)

    bad = []
    from concurrent.futures import ThreadPoolExecutor

    def check(u):
        st, _ = fetch(u, timeout=15)
        return u, st

    with ThreadPoolExecutor(max_workers=6) as ex:
        for u, st in ex.map(check, sorted(links)):
            if st != 200:
                bad.append({"url": u, "status": st, "linked_from": sorted(links[u])})
    bad.sort(key=lambda x: x["url"])

    report = {
        "base": base,
        "sitemap_urls": len(sitemap_urls),
        "sitemap_non200": [r for r in results if r["status"] != 200],
        "internal_links": len(links),
        "bad": bad,
    }
    print(f"사이트맵 {len(sitemap_urls)}개 · 200 아님 {len(report['sitemap_non200'])}")
    print(f"내부 링크 {len(links)}개 · 200 아님 {len(bad)}")
    for b in bad:
        print(f"  {b['status']} {urllib.parse.unquote(b['url'])}  <- 글 {len(b['linked_from'])}편")
    if out_json:
        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
    return 2 if (bad or report["sitemap_non200"]) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
