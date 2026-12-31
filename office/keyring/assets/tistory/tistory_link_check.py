#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""티스토리 「생활의 기술」 4xx 전수 검사기 v2 (2026-12-31 · 2일 주기 업데이트).

v1(12-21)이 놓친 것
-------------------
v1 은 사이트맵 URL + 각 글 페이지의 링크만 봤다. 그런데 12-31 GSC
「다른 4xx 문제로 인해 차단됨」 알림 뒤에 공개 크롤링을 해 보니,
`/tag` (태그 목록) 페이지 하나가 공개 글이 없는 태그 144개를 전부 링크하고
있었고(전부 404), 비공개 글 35편의 태그 17개가 사이드바 랜덤 태그 위젯에
더 있어 총 **161개 태그 URL 이 404** 였다. v1 은 이 두 곳을 보지 않았다.
또 링크가 본문(article) 안인지 사이드바(스킨)인지 구분하지 못했다.

v2 가 추가한 것
---------------
1. `/`, `/category`, `/category/*`, `/tag`, `/pages/*` 페이지의 링크까지 검사
2. 글 페이지 링크를 **본문(article)** 과 **페이지 전체(사이드바·위젯 포함)** 로 분리 기록
3. 4xx(400·401·403·404·410·429 등)를 상태별로 집계, 404/403 구분 출력
4. 페이지네이션 `/?page=N` 목록을 끝까지 넘겨 글 수를 사이트맵과 대조
5. `--cache-dir` 로 응답 캐시(재실행·검증용) · 순차 요청(동시 0) · 요청 간 0.25s
6. Googlebot UA 재확인 옵션 `--googlebot` (4xx URL 만)

사용법
------
    python3 tistory_link_check.py                        # 라이브 전수(약 6~8분, 순차)
    python3 tistory_link_check.py --json out.json
    python3 tistory_link_check.py --cache-dir <dir>      # 캐시 사용(검증용)
    python3 tistory_link_check.py --googlebot            # 4xx 를 Googlebot UA 로 재확인
    python3 tistory_link_check.py --base https://daily-saving-note.tistory.com

종료 코드: 0 = 4xx 없음, 2 = 4xx 있음, 1 = 입력/사이트맵 오류
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://daily-saving-note.tistory.com"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
GBOT = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
SLEEP = 0.25


class Fetcher:
    def __init__(self, cache_dir=None, sleep=SLEEP):
        self.cache_dir = cache_dir
        self.sleep = sleep
        self.mem = {}
        if cache_dir:
            os.makedirs(cache_dir, exist_ok=True)

    def _cpath(self, url, tag):
        return os.path.join(self.cache_dir, hashlib.sha1((tag + "|" + url).encode()).hexdigest() + ".json")

    def get(self, url, ua=UA, timeout=20, tag="page"):
        key = (tag, url)
        if key in self.mem:
            return self.mem[key]
        if self.cache_dir and os.path.exists(self._cpath(url, tag)):
            with open(self._cpath(url, tag), encoding="utf-8") as f:
                c = json.load(f)
            res = (c["status"], c["final"], c.get("body", ""), c.get("headers", {}))
            self.mem[key] = res
            return res
        # 비ASCII 경로(예: law.go.kr/법령/…)는 퍼센트 인코딩해야 urllib 가 보낸다
        fetch_url = url if url.isascii() else urllib.parse.quote(url, safe=":/?&=#%+,;@!$()*[]~-._")
        req = urllib.request.Request(fetch_url, headers={
            "User-Agent": ua, "Accept-Language": "ko-KR,ko;q=0.9",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"})
        try:
            r = urllib.request.urlopen(req, timeout=timeout)
            b = r.read()
            st, final, hdr = r.status, r.geturl(), dict(r.headers)
        except urllib.error.HTTPError as e:
            try:
                b = e.read()
            except Exception:
                b = b""
            st, final, hdr = e.code, url, dict(e.headers or {})
        except Exception as e:
            b = str(e).encode()
            st, final, hdr = -1, url, {}
        ctype = hdr.get("Content-Type", "")
        text = b.decode("utf-8", "ignore") if ("text" in ctype or "html" in ctype or b[:200].count(b"<") > 3) else ""
        rec = {"status": st, "final": final, "len": len(b), "headers": hdr,
               "body": text if len(text) < 400000 else ""}
        if self.cache_dir:
            with open(self._cpath(url, tag), "w", encoding="utf-8") as f:
                json.dump(rec, f, ensure_ascii=False)
        if st != -1 or not self.cache_dir:
            time.sleep(self.sleep)
        res = (st, final, rec["body"], hdr)
        self.mem[key] = res
        return res


def norm(u, base=BASE):
    u = html.unescape(u.strip())
    if u.startswith("//"):
        u = "https:" + u
    return urllib.parse.urljoin(base, u)


def classify(u, base=BASE):
    p = urllib.parse.urlparse(u)
    host = urllib.parse.urlparse(base).netloc
    img = p.path.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg", ".ico"))
    if p.netloc == host or p.netloc == "":
        if "/entry/" in p.path:
            return "entry"
        if "/category" in p.path:
            return "category"
        if "/tag" in p.path:
            return "tag"
        if "/pages/" in p.path:
            return "page"
        return "image_internal" if img else "internal"
    return "image_ext" if img else "external"


def extract_links(txt):
    out = []
    for h in re.findall(r'href=["\']([^"\']+)["\']', txt):
        out.append(norm(h))
    for s in re.findall(r'src=["\']([^"\']+)["\']', txt):
        out.append(norm(s))
    for ss in re.findall(r'srcset=["\']([^"\']+)["\']', txt):
        for part in ss.split(","):
            part = part.strip().split(" ")[0]
            if part:
                out.append(norm(part))
    for bg in re.findall(r'url\(["\']?([^"\')]+)["\']?\)', txt):
        if not bg.startswith("data:"):
            out.append(norm(bg))
    return [x.split("#")[0].strip() for x in out
            if x and not x.startswith(("mailto:", "javascript:", "data:"))]


def article_part(txt):
    """본문 영역만 잘라낸다(스킨 사이드바·관련글 제외)."""
    i = txt.find('class="tt_article_useless_p_margin contents_style"')
    if i < 0:
        i = txt.find('id="article-view"')
    if i < 0:
        return ""
    j = txt.find('<div class="related-articles"', i)
    if j < 0:
        j = txt.find("</article>", i)
    return txt[i:j if j > i else i + 60000]


def run(base, cache_dir=None, googlebot=False, max_posts=None):
    f = Fetcher(cache_dir)
    st, _, body, _ = f.get(base + "/sitemap.xml")
    if st != 200:
        print("사이트맵을 읽지 못했습니다:", st, base + "/sitemap.xml")
        return 1, None
    sm = re.findall(r"<loc>(.*?)</loc>", body)
    posts = [u for u in sm if "/entry/" in u]

    # 목록 페이지 /?page=N 끝까지(글 수 대조)
    list_posts, pages = [], []
    n = 1
    while n <= 30:
        u = base + "/" if n == 1 else base + "/?page=%d" % n
        st, _, b, _ = f.get(u)
        ents = []
        for e in re.findall(r'href="(https?://[^"/]+/entry/[^"#?]+)"', b):
            if e not in ents:
                ents.append(e)
        for r in re.findall(r'href="/entry/([^"#?]+)"', b):
            e = base + "/entry/" + r
            if e not in ents:
                ents.append(e)
        pages.append({"page": n, "url": u, "status": st, "entries": len(ents)})
        if not ents:
            break
        added = 0
        for e in ents:
            if e not in list_posts:
                list_posts.append(e)
                added += 1
        # 티스토리는 범위를 넘긴 ?page= 도 200 으로 마지막 목록을 돌려준다 → 새 글이 0이면 끝
        if added == 0:
            break
        n += 1

    checks = {}   # url -> {"status","final","type"}
    sources = {}  # url -> {"article": set(), "page": set()}

    def note(u, kind, src, where):
        sources.setdefault(u, {"article": set(), "page": set()})
        sources[u][where].add(src)
        if u not in checks:
            st, final, _, _ = f.get(u)
            checks[u] = {"status": st, "final": final, "type": kind}
        return checks[u]["status"]

    # 사이트맵 URL 전수
    for u in sm:
        k = classify(u, base)
        if k == "entry":
            k2 = "entry"
        elif k == "category":
            k2 = "category"
        elif k == "tag":
            k2 = "tag"
        elif k == "page":
            k2 = "page"
        else:
            k2 = "root"
        st, final, _, _ = f.get(u)
        checks.setdefault(u, {"status": st, "final": final, "type": k2})
        sources.setdefault(u, {"article": set(), "page": set()})

    # 글 페이지 링크(본문/사이드바 분리)
    for i, u in enumerate(posts):
        if max_posts and i >= max_posts:
            break
        st, _, b, _ = f.get(u)
        if st != 200:
            continue
        for c in extract_links(article_part(b)):
            note(c, classify(c, base), u, "article")
        for c in extract_links(b):
            note(c, classify(c, base), u, "page")

    # 목록·카테고리·태그 페이지의 링크(고아 태그가 여기서 드러난다)
    extra_pages = [base + "/", base + "/category", base + "/tag", base + "/guestbook"]
    extra_pages += [u for u in sm if "/category/" in u or "/pages/" in u]
    for p in extra_pages:
        st, _, b, _ = f.get(p)
        for c in extract_links(b):
            if c.startswith(base):
                note(c, classify(c, base), p, "page")

    bad = []
    for u, c in checks.items():
        if c["status"] != 200:
            s = sources.get(u, {"article": set(), "page": set()})
            bad.append({"url": u,
                        "decoded": urllib.parse.unquote(u),
                        "status": c["status"], "type": c["type"],
                        "from_article": len(s["article"]),
                        "from_page": len(s["page"]),
                        "sample_pages": sorted(s["page"])[:5]})
    bad.sort(key=lambda x: (x["status"], x["type"], x["url"]))

    gb = []
    if googlebot:
        for b in bad:
            st, final, _, _ = f.get(b["url"], ua=GBOT, tag="gbot")
            gb.append({"url": b["url"], "browser": b["status"], "googlebot": st})

    report = {
        "base": base,
        "checked_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "sitemap_urls": len(sm), "sitemap_posts": len(posts),
        "list_pages": pages, "list_unique_posts": len(list_posts),
        "list_vs_sitemap_diff": {"list_not_in_sitemap": sorted(set(list_posts) - set(posts)),
                                 "sitemap_not_in_list": sorted(set(posts) - set(list_posts))},
        "links_checked": len(checks),
        "by_status": {},
        "bad": bad,
        "googlebot_recheck": gb,
        "notes": [
            "type=tag 404 가 /tag 페이지(고아 태그)에서 온 경우 from_article=0 이고 sample_pages 에 /tag 가 있다.",
            "type=entry 404 는 본문(from_article>0) 내부 링크의 slug 오타일 가능성이 크다.",
        ],
    }
    by = {}
    for c in checks.values():
        k = str(c["status"])
        by[k] = by.get(k, 0) + 1
    report["by_status"] = by

    print("사이트맵 %d개(글 %d) · 목록 %d페이지 고유 글 %d개 · 사이트맵과 차이 %d"
          % (len(sm), len(posts), len(pages), len(list_posts),
             len(set(list_posts) ^ set(posts))))
    print("링크 %d개 검사 · 상태별 %s" % (len(checks), json.dumps(by, ensure_ascii=False, sort_keys=True)))
    print("4xx %d개" % len(bad))
    for b in bad:
        where = "본문" if b["from_article"] else ("목록" if b["sample_pages"] and ("/tag" in b["sample_pages"][0] or "/category" in b["sample_pages"][0]) else "사이드바")
        print("  %s %-6s [%s] %s  (from %d곳)"
              % (b["status"], b["type"], where, b["decoded"], b["from_article"] + b["from_page"]))
    if gb:
        same = sum(1 for g in gb if g["googlebot"] == g["browser"])
        print("Googlebot UA 재확인 %d/%d 동일 상태" % (same, len(gb)))
    return (2 if bad else 0), report


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=BASE)
    ap.add_argument("--json")
    ap.add_argument("--cache-dir")
    ap.add_argument("--googlebot", action="store_true")
    ap.add_argument("--max-posts", type=int)
    a = ap.parse_args(argv)
    code, rep = run(a.base.rstrip("/"), a.cache_dir, a.googlebot, a.max_posts)
    if a.json and rep is not None:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(rep, fh, ensure_ascii=False, indent=1)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
