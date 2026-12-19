#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""티스토리 「생활의 기술」 발행 전 검사기 (2026-12-15 신설 · T-229).

왜 만들었나
-----------
2026-12-12 애드센스가 '가치가 별로 없는 콘텐츠'로 반려됐고, 12-15 전수 재고표에서
공개 30편 전부가 ① 공식 출처 링크 0개 ② meta description 400자가 문장 붙음(마침표 뒤
공백 소실) ③ 자체 계산 예시·체크리스트 0개 라는 같은 결함을 갖고 있음을 실측했다.
사람이 매번 눈으로 확인하는 대신, 글을 저장하기 전에 이 검사기로 막는다.

사용법
------
    python3 analysis/tistory_lint_1215.py work/qa-1215/draft-live-sample.html
    python3 analysis/tistory_lint_1215.py <draft.html> --json out.json

종료 코드: 0 = P0 전부 통과, 2 = P0 실패 있음, 1 = 입력 오류

검사 항목
---------
P0 (하나라도 실패하면 발행 금지)
  S1 스니펫: 페이지의 meta[name=description] 원문을 직접 읽어 첫 155자에
     마침표 뒤 공백이 사라진 접합이 0건이고, 그 안에 '목차' 목록이 섞이지 않는다.
     (2026-12-17 수정: 예전에는 페이지 본문 앞부분(헤더 '본문 바로가기…')을 잘라
      검사해 실제 스니펫 접합을 통과로 처리했다. meta가 없는 본문 초안만
      티스토리 생성 규칙(태그 제거·줄바꿈 삭제 후 400자)을 재현해 대신 검사한다.)
     페이지 HTML을 넣으면 본문 검사(S2~S7)는 게시글 본문 컨테이너만 잘라 본다.
  S2 공식 출처: 본문에 공공기관 도메인 링크가 2개 이상, 서로 다른 도메인 2개 이상.
  S3 이미지: 2장 이상, alt 누락 0, 직접 캡처/실사용 이미지 1장 이상.
P1 (점수에 반영, 발행은 가능)
  S4 자체 가치: 계산 예시 표 또는 체크리스트 1개 이상.
  S5 분량: 공백 제외 2,000자 이상 · H2 5개 이상 · 표 1개 이상.
  S6 제목: 48자 이하, 첫 15자 안에 핵심 명사(숫자·기관명·제도명·주제 명사) 포함.
  S7 FAQ: Q1~Q3 이상.
"""
from __future__ import annotations

import html
import json
import re
import sys
import urllib.parse

# 공식 1차 출처로 인정하는 도메인 (2026-12-15 접속 확인분 위주)
OFFICIAL_DOMAINS = {
    "gov.kr", "go.kr", "or.kr", "ac.kr", "law.go.kr", "easylaw.go.kr",
    "hometax.go.kr", "bokjiro.go.kr", "nhis.or.kr", "nps.or.kr", "kotsa.or.kr",
    "fss.or.kr", "ksis.or.kr", "work24.go.kr", "moel.go.kr", "mohw.go.kr",
    "motie.go.kr", "ftc.go.kr", "kca.go.kr", "privacy.go.kr", "pipc.go.kr",
    "nts.go.kr", "kdp.amazon.com", "adr.go.kr", "kiscon.or.kr",
}
SNIPPET_LIMIT = 155      # 구글 SERP 스니펫 실표시 길이(데스크톱 기준)
DESC_LIMIT = 400         # 티스토리가 잘라 넣는 description 길이(실측 400자 고정)


def strip_all(h: str) -> str:
    h = re.sub(r"(?s)<!--.*?-->", "", h)
    h = re.sub(r"(?is)<(script|style|iframe|noscript)[^>]*>.*?</\1>", "", h)
    h = re.sub(r"(?is)<[^>]+>", "", h)
    h = html.unescape(h).replace("\xa0", " ")
    return h


def tistory_description(body_html: str) -> str:
    """티스토리 서버의 description 생성 규칙 재현 (12-15 실측으로 검증).

    태그를 지운 뒤 줄바꿈·탭을 '공백 없이' 삭제하고, 연속 공백만 1칸으로 줄인 뒤
    400자에서 자른다. 그래서 문단 경계의 마침표 뒤 공백이 사라진다.
    """
    t = strip_all(body_html)
    t = re.sub(r"[\r\n\t]+", "", t)
    t = re.sub(r" {2,}", " ", t).strip()
    return t[:DESC_LIMIT]


def meta_description(page_html: str) -> str | None:
    """페이지 HTML의 meta[name=description] content를 그대로 읽는다 (2026-12-17 신설)."""
    m = re.search(r'(?is)<meta\b[^>]*\bname=["\']?description["\']?[^>]*>', page_html)
    if not m:
        return None
    tag = m.group(0)
    c = re.search(r'(?is)\bcontent="([^"]*)"', tag) or re.search(r"(?is)\bcontent='([^']*)'", tag)
    if not c:
        return None
    return html.unescape(c.group(1)).strip()


def article_html(page_html: str) -> str:
    """페이지 HTML을 넣으면 게시글 본문 컨테이너만 잘라 본다. 본문 초안은 그대로 돌려준다."""
    i = page_html.find('tt_article_useless_p_margin contents_style')
    if i == -1:
        return page_html
    start = page_html.rfind('<', 0, i)
    j = page_html.find('<!-- System - START -->', i)
    if j == -1:
        j = len(page_html)
    return page_html[start:j]


def text_of(body_html: str) -> str:
    t = strip_all(body_html)
    return re.sub(r"\s+", " ", t).strip()


def official_links(body_html: str):
    links = re.findall(r'(?is)<a\b[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', body_html)
    ok = []
    for href, label in links:
        host = urllib.parse.urlparse(href).netloc.lower().removeprefix("www.")
        if any(host == d or host.endswith("." + d) for d in OFFICIAL_DOMAINS):
            ok.append((href, re.sub(r"<[^>]+>", "", label).strip()[:60]))
    return ok


def check(body_html: str, title: str = "", assets_dir: str | None = None) -> dict:
    res = {"findings": [], "score": 0, "p0_failed": 0, "p1_failed": 0}
    meta_desc = meta_description(body_html)
    art = article_html(body_html)
    if meta_desc is not None:
        desc = meta_desc[:DESC_LIMIT]
        desc_src = "meta[name=description]"
    else:
        desc = tistory_description(re.sub(r"(?is)<title[^>]*>.*?</title>", "", art))
        desc_src = "body-simulated"
    body_html = art
    text = text_of(body_html)
    snippet = desc[:SNIPPET_LIMIT]

    def add(code, level, ok, msg, detail=""):
        res["findings"].append({"code": code, "level": level, "ok": bool(ok), "msg": msg, "detail": detail})
        if not ok:
            res["p0_failed" if level == "P0" else "p1_failed"] += 1

    # S1 스니펫
    joined = re.findall(r"(?<=[.!?])(?=[가-힣A-Za-z])", snippet)
    has_toc = ("목차" in snippet) or bool(re.search(r"\b1\.\s", snippet))
    add("S1", "P0", not joined and not has_toc,
        "S1 스니펫(첫 155자)에 문장 접합·목차가 없다",
        f"출처={desc_src} · 접합 {len(joined)}건 {joined[:5]} · 목차포함={has_toc} · 첫155자='{snippet[:60]}…'")

    # S1b 메타 설명 156~400자 (2026-12-18 신설 · T-271)
    #   왜: S1 은 구글 스니펫에 보이는 첫 155자만 봤다. 그런데 티스토리는 본문 앞 400자를
    #   meta description 에 그대로 넣고, 12-17 실측에서 63번은 329자 지점에 '…점입니다.목차1.'
    #   접합 + 330~399자 목차 7줄 + 400자 중간 절단이 있었는데도 S1 '100점'으로 통과했다.
    #   네이버·다음 스니펫과 AI 요약은 400자 쪽을 더 길게 읽으므로 같은 결함을 P1 로 잡는다.
    tail = desc[SNIPPET_LIMIT:DESC_LIMIT]
    tail_joined = re.findall(r"(?<=[.!?])(?=[가-힣A-Za-z])", tail)
    tail_toc = ("목차" in tail) or bool(re.search(r"(?m)^\s*\d\.\s", tail)) or bool(re.search(r"[.?!]\s*\d\.\s*[가-힣]", tail))
    #   400자 절단 판정 (2026-12-18 수정 · T-274)
    #   티스토리는 400자에서 자를 때 본문 텍스트 앞 398자에 '..'를 붙여 400자로 맞춘다.
    #   12-18 실측 13편(63·67·57·30·52·16 등) 전부 398자+'..'였고, 30번은 398번째 글자가
    #   마침표였는데도 '..'가 그대로 붙었다. 그래서 '끝이 ..'라는 것 자체는 결함이 아니고,
    #   그 앞 텍스트가 문장부호로 끝나는지(= 문장이 완결된 지점에서 잘렸는지)를 봐야 한다.
    #   수정 전 판정은 모든 글을 무조건 실패시켜(S1b 100점 불가) 기준으로 쓸 수 없었다.
    _tail_txt = desc.rstrip()
    _cut_body = _tail_txt[:-2] if (len(desc) >= DESC_LIMIT and _tail_txt.endswith("..")) else _tail_txt
    cut = (len(desc) >= DESC_LIMIT) and not re.search(r"[.!?\"'’”)\]]$", _cut_body.rstrip())
    add("S1b", "P1", not tail_joined and not tail_toc and not cut,
        "S1b 메타 설명 156~400자에 문장 접합·목차·중간 절단이 없다",
        f"출처={desc_src} · 전체 {len(desc)}자 · 156~400자 접합 {len(tail_joined)}건 {tail_joined[:3]} · "
        f"목차포함={tail_toc} · 400자 중간절단={cut} · 절단앞끝='{_cut_body[-25:]}' · 끝='{desc[-40:]}'")

    # S2 공식 출처
    off = official_links(body_html)
    hosts = {urllib.parse.urlparse(h).netloc.lower().removeprefix("www.") for h, _ in off}
    add("S2", "P0", len(off) >= 2 and len(hosts) >= 2,
        "S2 공식 1차 출처 링크 2개 이상(서로 다른 도메인)",
        f"공식링크 {len(off)}건 · 도메인 {sorted(hosts)}")

    # S3 이미지
    imgs = re.findall(r"(?is)<img\b[^>]*>", body_html)
    alt_missing = sum(1 for i in imgs if not re.search(r'alt="[^"]{2,}"', i))
    placeholders = [i for i in imgs if re.search(r'alt="[^"]*(발행 시|자리|placeholder|TODO)', i)]
    real = [i for i in imgs if re.search(r'alt="[^"]*(캡처|직접|실화면|실사용)[^"]*"', i)
            or re.search(r'(?:data-src|src)="[^"]*(?:capture|shot|screen)[^"]*"', i)]
    missing_files = []
    if assets_dir:
        import os
        for i in imgs:
            s = re.search(r'(?:data-src|src)="([^"]+)"', i)
            if s and not s.group(1).startswith("http"):
                p = os.path.join(assets_dir, s.group(1))
                if not os.path.exists(p):
                    missing_files.append(s.group(1))
    add("S3", "P0", len(imgs) >= 2 and alt_missing == 0 and len(real) >= 1
        and not placeholders and not missing_files,
        "S3 이미지 2장 이상 · alt 누락 0 · 직접 캡처 1장 이상 · 자리표시/누락 파일 0",
        f"이미지 {len(imgs)}장 · alt누락 {alt_missing} · 직접캡처 {len(real)}장 · "
        f"자리표시 {len(placeholders)} · 없는 파일 {missing_files}")

    # S4 자체 가치
    has_calc = bool(re.search(r"(계산\s*(예시|방법)|예시\s*[1-3]|시뮬레이션)", text)) and len(re.findall(r"(?is)<table", body_html)) >= 1
    has_check = "체크리스트" in text or "확인 목록" in text
    add("S4", "P1", has_calc or has_check, "S4 이 글에만 있는 계산 예시 또는 체크리스트",
        f"계산예시={has_calc} · 체크리스트={has_check}")

    # S5 분량·구조
    chars = len(re.sub(r"\s", "", text))
    h2 = len(re.findall(r"(?is)<h2", body_html))
    tables = len(re.findall(r"(?is)<table", body_html))
    add("S5", "P1", chars >= 2000 and h2 >= 5 and tables >= 1, "S5 2,000자 이상·H2 5개 이상·표 1개 이상",
        f"{chars}자 · H2 {h2} · 표 {tables}")

    # S6 제목 (2026-12-17 수정: 첫 15자 안의 숫자·제도명·주제 명사를 인정하도록 목록 확장 — 예전에는
    #     검사·보험 등 고정 13단어만 봐서 '금리인하요구권·전세보증금·차상위계층·증여세' 제목이 전부 실패했다)
    t = title or ""
    head = t[:15]
    kw = bool(re.search(r"\d", head)) or bool(re.search(
        r"(검사|보험|지원금|청약|환급|과태료|연금|세금|신고|자격|절차|계산|"
        r"금리|대출|신용|예금|이자|적금|소득|증여|상속|전세|보증금|월세|건강|퇴직|실업|"
        r"자동차|할인|마일리지|요금|감면|혜택|주민|통신|연말정산|청년|난방|전기|가스|"
        r"차상위|수급|복지|기초생활|임대|분양|등기|가족관계|육아|출산|교육|학자금|장학|"
        r"운전면허|여권|주민등록|전입|인감|법원|이혼|양육|재산세|취득세|양도세|부가세|소득세)", head))
    add("S6", "P1", 0 < len(t) <= 48 and kw, "S6 제목 48자 이하 · 첫 15자에 숫자·제도명·주제어 포함",
        f"'{t}' ({len(t)}자) · 첫15자='{head}' · 주제어={kw}")

    # S7 FAQ
    q = len(re.findall(r"(?m)^\s*(?:\*\*)?Q[0-9]", text)) or len(re.findall(r"Q[1-9][.)]", text))
    add("S7", "P1", q >= 3, "S7 FAQ 3문항 이상", f"Q {q}개")

    total = len(res["findings"])
    res["score"] = round(100 * sum(1 for f in res["findings"] if f["ok"]) / total)
    res["chars"] = chars
    res["desc_len"] = len(desc)
    res["desc_source"] = desc_src
    res["snippet"] = snippet
    return res


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    path = argv[1]
    out_json = None
    if "--json" in argv:
        out_json = argv[argv.index("--json") + 1]
    body = open(path, encoding="utf-8", errors="replace").read()
    title = ""
    m = re.search(r"(?is)<title[^>]*>(.*?)</title>", body)
    if m:
        title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
    import os
    r = check(body, title, assets_dir=os.path.dirname(os.path.abspath(path)))
    print(f"== {path}")
    print(f"   점수 {r['score']} · P0 실패 {r['p0_failed']} · P1 실패 {r['p1_failed']} · 본문 {r['chars']:,}자")
    for f in r["findings"]:
        print(f"   [{'통과' if f['ok'] else '실패'}] {f['code']} {f['level']} {f['msg']}")
        if not f["ok"]:
            print(f"          └ {f['detail']}")
    if out_json:
        json.dump(r, open(out_json, "w"), ensure_ascii=False, indent=1)
    return 0 if r["p0_failed"] == 0 else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
