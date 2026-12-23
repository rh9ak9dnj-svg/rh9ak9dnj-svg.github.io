# T-331 — `rq-doking3-guide-boost` 승인 시 즉시 실행 체크리스트 (2026-12-23)

- 작성: 2026-12-23 12:2x KST · 도킹3 · 회차 `R-2026-12-23-1600` · 인박스 `T-331`③
- 대상 결재: **`rq-doking3-guide-boost`** — WonBack 공개 보강 2건(범위 A `retainer-floor/guide/` 완결 아티클·FAQPage·about 내부 링크 / 범위 B WonBack 홈 첫 문단 검색어·제휴 블록 위치) · 0원 · 마감 12-24
- 상세 제안 원문: `t318-proposal-gsc-2026-12-22.md` §3.1·§3.2
- **승인 상태: 미승인.** `office/decisions/doking3.jsonl` 3행(`d-1214-001`·`d-1218-002`·`d-1219-003`)뿐이고 `rq-doking3-guide-boost` 결정 없음 → **공개 파일 수정 0건 · GSC 색인 요청 0회**. 아래는 승인이 붙는 순간 그대로 실행할 수 있게 미리 재 둔 기준선·절차다.
- 이 문서를 쓰면서 수정한 공개 파일: **0건**. (읽기·md5·curl·git log 조회만 했다.)

## 0. 승인 확인 — 실행 전 첫 줄

```bash
cd rh9ak9dnj-svg.github.io
grep -n "rq-doking3-guide-boost" office/decisions/*.jsonl
```
- `"decision": "확정"`(또는 승인 취지) 행이 있고 그 `at` 이 오늘보다 뒤·오늘인지 확인한다. **행이 없으면 여기서 멈춘다**(공개 수정 0).
- 승인이 확인되면 `python3 office/round_sync.py --id doking3 --beat` 로 회차 확인을 새로 남긴 뒤 시작한다.

## 1. 수정 전 기준선 (실측 2026-12-23 12:20 KST · HEAD `8d1d05f`)

| 파일 | `git log -1` | md5 (로컬) | 크기 | 라이브 HTTP / 크기 / md5 (12-23 12:20:07) |
|---|---|---|---:|---|
| `retainer-floor/guide/index.html` | `eb9ef8c` 2026-12-21 12:20:22 +0900 도킹2 | `2d2d556d6ba829737f34c641d4b0c644` | 14,581 B | **200** · 14,581 B · md5 동일 |
| `retainer-floor/index.html` | `eb9ef8c` 2026-12-21 12:20:22 +0900 도킹2 | `8b52bcc268d65042704462d60da306a8` | 21,965 B | **200** · 21,965 B · md5 동일 |
| `about.html` | `02962d0` 2026-12-19 12:37:20 +0900 도킹3 | `2972a6a12962ac22de66a233d887d8f4` | 4,486 B | **200** · 4,486 B · md5 동일 |
| `index.html` (WonBack `/`) | `f64dfa9` 2026-12-16 12:00:19 +0900 도킹3 | `4e8463df861364079ec2458416e7c7db` | 33,379 B | **200** · 33,379 B · md5 동일 |
| `sitemap.xml` | `eb9ef8c` 2026-12-21 12:20:22 +0900 도킹2 | `0538173b66e453d37b8466705727d639` | 2,075 B | **200** · 2,075 B · md5 동일 |
| `climate-card.html` (수정 대상 아님·회귀 참고) | `dd51ede` 2026-12-22 12:01:55 +0900 도킹3 | `09dac626479980a471641e2819ca21f7` | 37,907 B | — |
| `privacy.html` / `terms.html` (수정 대상 아님) | `02962d0` 2026-12-19 12:37:20 +0900 도킹3 | `0cc5c8286cc96b82f0f4d564b806c9eb` / `cdde856c8027f277f3b0e3b8135e207c` | 5,414 / 5,182 B | — |

- 라이브 URL(전부 200 · `curl -sS -o … -w '%{http_code} %{size_download}'`, 12:20:07 KST):
  - `https://rh9ak9dnj-svg.github.io/retainer-floor/guide/` → 200 · 14,581 B · md5 `2d2d556d…` (로컬과 동일 = 라이브가 HEAD 와 같다)
  - `https://rh9ak9dnj-svg.github.io/retainer-floor/` → 200 · 21,965 B · md5 `8b52bcc2…`
  - `https://rh9ak9dnj-svg.github.io/about.html` → 200 · 4,486 B · md5 `2972a6a1…`
  - `https://rh9ak9dnj-svg.github.io/` → 200 · 33,379 B · md5 `4e8463df…`
  - `https://rh9ak9dnj-svg.github.io/sitemap.xml` → 200 · 2,075 B · md5 `0538173b…`
- 12-22 10:10(HEAD `3cfe147`) 이후 `retainer-floor/`·`about.html`·`index.html`·`sitemap.xml` 을 건드린 커밋 **0건**(12-23 12:20 `git log -1` 이 `eb9ef8c`·`02962d0`·`f64dfa9` 그대로).
- 실행 직전 **한 번 더** `git pull --rebase origin main` 하고 위 표의 `git log -1`·`md5sum` 이 그대로인지 확인한다. 다르면 이 표를 먼저 갱신하고 변경분을 검토한 뒤 실행한다.

## 2. 범위 A — `retainer-floor/guide/index.html` 현재 상태(12-23 실측)

| 항목 | 현재 값(기준선) | 승인 뒤 목표 |
|---|---|---|
| `<title>` | `The retainer floor: what an hour has to earn — the four numbers` | 유지 |
| H1 | `The retainer floor` | 유지 |
| 본문 분량 | **약 600단어 / 3,514자** (`<article>`, 태그 제외) · 12-22 기준 598단어/3,506자 | **1,200단어 이상** — (a) 샘플 12계정 표(계산기·워크북의 기존 공개 숫자만) · (b) "10분 예시" 기존 식 3개에 숫자 넣기 · 새 주장·새 수치 0 |
| H2 (6) | The four numbers · Why the gap matters more than the margin · What a discount costs · Scope is a decision, not a default · Do it in ten minutes · Two files, if you want the whole model | 유지 + FAQ 절 추가 |
| H3 (4) | 1. Fully loaded cost per billable hour · 2. The floor · 3. The effective rate · 4. The gap | 유지 |
| 표 | 1 (operating margin × 5/10/20% off) | + 샘플 12계정 표 |
| 이미지 | 0 | 0 유지 |
| FAQ | **0** · FAQPage JSON-LD 없음 | **계산기 FAQ 5문항을 문자 그대로 이식 + FAQPage JSON-LD**(질문·답 문자열이 화면과 정확히 일치) · 기존 Article+BreadcrumbList `@graph` 유지 |
| JSON-LD | 1블록 · `@graph`: `Article`, `BreadcrumbList` · datePublished 2026-12-08 · dateModified 2026-12-21 | `Article`+`BreadcrumbList`+`FAQPage` · dateModified = 배포일 |
| 외부 링크 | **9** (kingsearch.gumroad.com 5 · notion.com 4) + 자기 `/retainer-floor/` 3 | **3** (무료 키트 · 유료 워크북 · Notion 1) — 문맥 링크 `/retainer-floor/`("The four numbers, worked out →")와 푸터 계산기 링크는 유지 |
| CTA 박스 | `.cta` 그리드 1개 · 그 안에 `box` **2개**(무료 키트 / 유료 워크북) | **본문 끝 1개**로 정리 |
| meta description | **185자** | **155자 이내**(검색어·혜택 유지) |
| 수정일 표기 | `dateModified` 2026-12-21 · `og:article:modified_time` 2026-12-21 · 본문 표시 수정일 12-21 | 배포일로 함께 갱신(한 곳만 바꾸고 끝내지 않는다) |
| canonical | self `https://rh9ak9dnj-svg.github.io/retainer-floor/guide/` | 유지 |
| robots | `index,follow,max-image-preview:large` | 유지 |

### 계산기 FAQ 5문항(문자 그대로 이식 대상 — `retainer-floor/index.html` FAQPage JSON-LD 원문)

1. `What is a retainer floor?`
2. `Why divide by one minus the margin instead of adding it?`
3. `What is an effective hourly rate?`
4. `Why use billable hours instead of 2,080 hours per person?`
5. `Is this the same arithmetic as the paid workbook?`

- 답변도 `retainer-floor/index.html` 의 FAQPage `acceptedAnswer.text` 를 **문자 그대로** 복사하고 화면 FAQ 에도 같은 문장을 쓴다(화면과 JSON-LD 문자열 불일치가 흔한 실수 — 배포 뒤 파싱해 대조한다).

## 3. 범위 A — `about.html` 현재 상태

- `href` 안에 `retainer-floor` 가 **0건**(12-23 확인). 현재 링크: `./`, `./#calc`, `climate-card.html`, `./#guide`, `./#faq`, `about.html`, `privacy.html`, `terms.html`, `mailto:…`.
- 본문 도입: "WonBack is a small independent site built in Seoul. It makes free calculators for the money questions travellers ask in Korea…" — **현재 이 페이지에 'KingSearch' 라는 문자열은 없다**(제안서의 "운영 주체(KingSearch) 소개"는 문장이 아니라 위치 뜻으로 읽고, 사이트 소개 문단 아래에 링크를 단다. 새 주장 0).
- 할 일: `/retainer-floor/` 와 `/retainer-floor/guide/` 링크를 **1개씩** 추가 → guide 인바운드 1→2페이지, `/retainer-floor/` 인바운드 0→1페이지.

## 4. 범위 B — WonBack 홈 `index.html` 현재 상태(12-23 실측)

- H1: `Korea tax refund calculator: what you actually get back`
- **lede 첫 문장: `Add each receipt from your shopping day.`** (≈6,654번째 문자) — 정확 검색어 `Korea tax refund calculator` 가 이 첫 문장에 없다(H1·title 에는 있음).
  - 교체 예(제안서 §3.2 · 주장·수치 변화 0): "This Korea tax refund calculator applies the ₩15,000 minimum, the in-store refund caps and the refund tiers to each receipt from your shopping day, then shows what you would actually receive — not just the VAT."
- 제휴 블록: `#arrival`(Klook 3카드, ≈10,979) · `#stay`(Trip.com 2카드, ≈13,857) 이 **계산기 바로 아래 · `The short answer` H2(≈16,172) 앞**에 있다. → 본문 핵심 안내(H2 7개) 뒤·FAQ 앞으로 이동 검토(링크·제휴 고지·`rel="sponsored nofollow noopener"` 유지, 삭제 금지 · 최종 위치는 승인 시 확정).
- H2 13개 · FAQPage JSON-LD 있음(FAQ 9문항) · Klook 언급 7회 · Trip.com 5회.

## 5. 실행 단계 (승인 직후 · 30~60분 · 0원)

1. `git pull --rebase origin main` · §0 승인 확인 · §1 기준선 재확인(다르면 표 갱신).
2. `retainer-floor/guide/index.html` 수정: 본문 1,200단어+(샘플 12계정 표·10분 예시) → FAQ 5문항(문자 그대로)+FAQPage JSON-LD → CTA 2→1 · 외부 링크 9→3 · desc 155자 이내 · dateModified/표시 수정일 배포일로.
3. `about.html` 수정: `/retainer-floor/`·`/retainer-floor/guide/` 링크 1개씩.
4. `index.html` 수정: lede 첫 문장 검색어 반영(범위 B-1) · 제휴 블록 위치 이동(범위 B-2 · 최종 위치는 승인 시 확정).
5. `sitemap.xml`: guide `lastmod` 를 배포일로 갱신(필요 시).
6. 커밋·푸시: 사이트 파일은 root 커밋이다(`office/push.sh` 허용 경로 밖). 도킹3 명의로 `git add retainer-floor/guide/index.html about.html index.html sitemap.xml` → `git commit` → `git push origin HEAD:main`. (선례: `02962d0`·`f64dfa9`·`dd51ede` 도킹3 사이트 커밋)
7. **배포 검증**:
   - GitHub Pages 빌드 success 확인(푸시 뒤 1~2분).
   - 라이브 curl: 4개 URL 200 + 크기 증가(guide 는 1,200단어+ 로 커짐)·md5 가 새 로컬 md5 와 같은지. guide HTML 에서 `FAQPage` JSON-LD 파싱 → 5문항 질문·답 문자열이 화면 FAQ·계산기 FAQPage 와 **문자 그대로** 같은지 스크립트 대조.
   - **WonBack 회귀 14/14 (라이브)**: 12-22 통과 명령 그대로 —
     ```bash
     cd rh9ak9dnj-svg.github.io
     WONBACK_CHROME=/workspace/.verify/browsers/chromium-1148/chrome-linux/chrome \
     LD_LIBRARY_PATH=/workspace/.verify/sysroot/usr/lib/x86_64-linux-gnu:/workspace/.verify/sysroot/lib/x86_64-linux-gnu \
     python3 office/keyring/assets/wonback/regression.py --json /tmp/regression-1223-guide-boost.json
     ```
     → **14/14 · exit 0** (320px·200% 넘침 0px · 표 내부 0px · 환급 경계 · FAQPage 9문항 · C6 동률/할증). 결과를 `office/keyring/assets/wonback/regression-14-live-<날짜>.md` 로 남긴다.
   - 375px·320px 에서 새 표·FAQ 넘침 0px 확인(기존 회귀가 색인 페이지로만 재므로 guide 도 눈으로·DOM 으로 본다).
8. **GSC 색인 요청 1회 (배포 뒤에만)**:
   - Search Console 속성 `https://rh9ak9dnj-svg.github.io/` (소유 계정 세션 `/u/1`) → URL 검사 → `https://rh9ak9dnj-svg.github.io/retainer-floor/guide/` → **"색인 생성 요청" 1회** 클릭.
   - 12-22 검사 상태: "URL이 Google에 등록되어 있지 않음" · "크롤링됨 - 현재 색인이 생성되지 않음" · 최근 크롤링 2026. 12. 19. 오후 12:23:52. 12-22 에는 버튼을 누르지 않았다.
   - 캡처(상단 계정 아바타 가림 — A-95·A-98) → `office/keyring/assets/wonback/gsc-guide-request-<날짜>.png` · 결과를 md 로 남긴다. **요청은 1회만**(할당량·중복 요청 금지).
   - 페이지 색인 보고서(현재 최종 업데이트 26.12.18 · 색인 6/미색인 1)에 반영되는지는 2~4주 관찰(1주 보장 아님).
9. 기록: 증거 md + 캡처 커밋 · `office/agents/doking3.json` 갱신(완료 항목·requests 에서 guide-boost 제거) · `check_agent.py`/`check_all.py` 0 통과 · `bash office/push.sh doking3 "…"`.

## 6. 문제 시 즉시 롤백

- 배포 커밋 해시 `X` 를 기록해 둔다.
- **전체 되돌리기**: `git revert --no-edit <X>` → `git commit` → `git push origin HEAD:main` (Pages 1~2분 뒤 재배포).
- **부분 되돌리기**(파일 하나만): `git checkout <X>^ -- <파일>` 로 이전 내용을 작업트리에 되돌려 새 커밋 → push. (예: `index.html` 제휴 블록만 원위치)
- 되돌린 뒤 확인: 라이브 md5 가 §1 기준선(`2d2d556d…`·`8b52bcc2…`·`2972a6a1…`·`4e8463df…`·`0538173b…`)으로 돌아왔는지 curl 로 대조 · 회귀 `regression.py` 라이브 **14/14** 재실행.
- 롤백 뒤 GSC 색인 요청은 하지 않는다(상태 확인만).
- 사전 백업: 기준선 커밋 `8d1d05f` 가 그대로 존재하고 §1 md5 표가 그 값이다 — 별도 태그는 만들지 않아도 된다.

## 7. 승인 전 절대 금지 (이번 회차 0건 확인)

- 공개 사이트 파일(`retainer-floor/`·`about.html`·`index.html`·`sitemap.xml`) 수정 **0건**
- GSC "색인 생성 요청" **0회**
- AdSense 신청·`ads.txt` 변경 0건
- (참고) 다른 결재 `rq-doking3-wfperm`·`rq-doking3-creator`·`rq-doking3-pa06`·`rq-doking3-deprecatedplan` 도 미승인 — blocked 유지
