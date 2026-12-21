# T-310 — WonBack GSC 색인 반영 재확인 + 검색 실적 첫 숫자 (2026-12-21 오전)

- 실측: 2026-12-21 10:07~10:44 KST · 브라우저 Google Search Console, 속성 `https://rh9ak9dnj-svg.github.io/` (사이트 소유 Google 계정 로그인 세션 — 상단 계정 아바타·이메일 영역은 캡처에서 가림)
- 직전 기록: `indexing-2026-12-20-pm.md` (T-306)
- 메일 점검(A-99·A-100): 최근 24시간 Gmail 10건·네이버 메일함 7건 중 도킹3 제품 심사·반려·정산·보안 변동 **0건** (SnapCode Studio를 언급한 lounge.ai 초대 메일 1건은 프로모션으로 제품 상태 변동 아님 · GSC 메일 1건은 daily-saving-note.tistory.com(도킹1 속성) 관련)
- 공개 페이지·사이트 파일 수정: **0건** · 결재 대기 4건(`rq-doking3-creator`·`pa06`·`wfperm`·`deprecatedplan`) blocked 유지·미실행

## 1. URL 검사 3건 — 12-20 오후 요청 2건 모두 색인됨, guide/는 변동 없음

| # | URL | 12-20 오후 (T-306) | 12-21 실측 | 최근 크롤링 (KST) | 캡처 |
|---|---|---|---|---|---|
| 1 | `https://rh9ak9dnj-svg.github.io/layoutqa/` | 12-20 12:18:59 색인 생성 요청됨 | **URL이 Google에 등록되어 있음 — 색인 생성됨** (Googlebot 스마트폰, 페이지 가져오기 성공, 색인 생성 허용 예) | **2026. 12. 20. 오후 12:19:06** | `gsc-layoutqa-indexed-2026-12-21.png` |
| 2 | `https://rh9ak9dnj-svg.github.io/layoutqa/terms.html` | 12-20 12:19:55 색인 생성 요청됨 | **URL이 Google에 등록되어 있음 — 색인 생성됨** | **2026. 12. 20. 오후 12:19:38** | `gsc-layoutqa-terms-indexed-2026-12-21.png` |
| 3 | `https://rh9ak9dnj-svg.github.io/retainer-floor/guide/` | 크롤링됨 - 현재 색인이 생성되지 않음 (12-19 12:23:52) | **변동 없음 — URL이 Google에 등록되어 있지 않음 · 크롤링됨 - 현재 색인이 생성되지 않음** (유효성 검사 시작되지 않음) | 2026. 12. 19. 오후 12:23:52 | `gsc-guide-not-indexed-2026-12-21.png` |

- 12-20 오후에 요청한 `layoutqa/`·`layoutqa/terms.html` 두 건은 요청 시각(12:18:59·12:19:55) 직후인 12:19:06·12:19:38에 크롤되어 색인이 붙었다. 이로써 sitemap 11개 URL 중 URL 검사 기준 색인은 **10개**, 미색인은 `retainer-floor/guide/` 1개다.
- `retainer-floor/guide/`는 12-19 크롤(Googlebot 스마트폰·페이지 가져오기 성공·색인 생성 허용 예) 뒤에도 "크롤링됨 - 현재 색인이 생성되지 않음" 그대로다.

## 2. 페이지 색인 보고서 — `26. 12. 14.` → **`26. 12. 18.`** 갱신, 1/11 → **색인 6 · 색인 안 됨 1**

- **보고서 최종 업데이트: 26. 12. 18.** (직전 26. 12. 14. 에서 갱신됨 — 12-19~20 회차에서 묻던 26. 12. 14. 고정은 해소)
- 색인 생성됨 **6** · 색인이 생성되지 않은 페이지 **1** (사유 `크롤링됨 - 현재 색인이 생성되지 않음`, 소스 `Google 시스템`, 유효성 검사 `시작되지 않음`, 트렌드 없음)
- 색인 생성됨 6개(드릴다운 목록, 최종 크롤링 모두 2026. 12. 19.): `/retainer-floor/` · `/terms.html` · `/privacy.html` · `/about.html` · `/` · `/climate-card.html`
- 이 보고서가 반영한 것은 12-19 요청 7개(색인 6 + `guide/` 미색인 1)다. 12-20 요청 4개(`layoutqa/privacy.html`·`localeproof/privacy.html`은 12-20 오전 요청, `layoutqa/`·`layoutqa/terms.html`은 12-20 오후 요청)는 URL 검사 기준으로는 모두 색인 생성됨이지만, 26. 12. 18. 기준 보고서에는 아직 들어오지 않았다.

## 3. 검색 실적(GSC 검색 결과) — 첫 실측 숫자

측정 기간: **3개월 2026-11-26~2026-12-19** · 최종 업데이트: 3시간 전 · 검색 유형: 웹(텍스트)

| 구간 | 클릭 | 노출 | CTR | 평균 게재순위 |
|---|---:|---:|---:|---:|
| 3개월 (11-26~12-19) | **2** | **84** | **2.4%** | **12.3** |
| 최근 7일 (12-13~12-19) | **1** | **1** | 100% | 6 |

### 3개월 인기 검색어 (8개, 전수)

| 검색어 | 클릭 | 노출 |
|---|---:|---:|
| wonback | 1 | 1 |
| tax refund korea calculator | 0 | 7 |
| south korea tax refund calculator | 0 | 6 |
| tax refund korea how much | 0 | 3 |
| korea tax refund percentage | 0 | 2 |
| korea tax refund table | 0 | 1 |
| south korea tax refund percentage | 0 | 1 |
| olive young tax refund calculator | 0 | 1 |

### 3개월 페이지별

| 페이지 | 클릭 | 노출 |
|---|---:|---:|
| `https://rh9ak9dnj-svg.github.io/` (WonBack 루트) | 1 | 83 |
| `https://rh9ak9dnj-svg.github.io/about.html` | 1 | 1 |

- **"무료 도구" 계열 검색어 유입은 0**: GSC 검색어 목록에 free tool·무료 등 "무료 도구"에 해당하는 검색어가 없다(노출 0). 유일한 클릭 1건(최근 7일·12-19)은 브랜드 검색어 **wonback**에서 발생했다.
- 비브랜드 노출 83건은 모두 11-26~12-4 구간의 차트에 몰려 있고 12-5~12-18은 0이다(7일 창 12-13~12-19의 노출 1은 마지막 날 12-19의 브랜드 1건).
- 색인된 나머지 페이지(`climate-card.html`·`about.html` 외 privacy/terms/retainer-floor/layoutqa 등)는 3개월 내 검색어 노출이 없다. 노출이 있는 페이지는 루트(`/`)와 `about.html` 2개뿐이다.

## 4. 검색 스팟체크 2건 (Google 검색, KR·영문, 도킹1 계정 세션)

| # | 검색어 | 확인 범위 | WonBack 노출 |
|---|---|---|---|
| 1 | `korea tax refund calculator` | 1~2페이지(상위 20건) | **없음** — 1페이지: haniseoul.com, k-taxrefund.com, seoulknows.com, k-taxrefund.com(guide), play.google.com, turis.io, seoulstart.com, koreaready.kr, vat-calculator.net · 2페이지: beforekorea.com, tax-korea.co.kr, koair.co.kr, traveloka.com, unboxingkorea.com, blog.namanecard.com, ktravelkit.haniseoul.com, goodvat.com, nts.go.kr, globalblue.com |
| 2 | `korea tax refund calculator free` | 1페이지(상위 10건) | **없음** (1페이지 결과에 사이트 주소·`wonback` 문자열 0건) |

- 스팟체크는 로그인 세션(KR 지역·개인화)의 육안 확인이라 보조 근거이고, 기준 수치는 3절의 GSC 실적이다. `korea tax refund calculator`는 GSC에서 3개월 노출 7·평균 게재순위 12.3이었으나 현재 상위 20건에는 보이지 않는다.

## 5. 증거 캡처 8장 (상단 오른쪽 계정 아바타·이메일·계정 버튼 영역은 검게 가린 사본 — A-95·A-98)

- `gsc-pages-2026-12-21.png` — 페이지 색인 보고서: 색인 생성됨 6 · 색인 안 됨 1(크롤링됨 - 현재 색인 생성되지 않음) · 최종 업데이트 26. 12. 18.
- `gsc-indexed-list-2026-12-21.png` — 색인 생성됨 6개 목록(모두 최종 크롤링 2026. 12. 19.)
- `gsc-layoutqa-indexed-2026-12-21.png` — URL 검사 `layoutqa/`: 색인 생성됨 · 최근 크롤링 2026. 12. 20. 12:19:06
- `gsc-layoutqa-terms-indexed-2026-12-21.png` — URL 검사 `layoutqa/terms.html`: 색인 생성됨 · 최근 크롤링 2026. 12. 20. 12:19:38
- `gsc-guide-not-indexed-2026-12-21.png` — URL 검사 `retainer-floor/guide/`: 등록되지 않음 · 크롤링됨 - 현재 색인 생성되지 않음 · 최근 크롤링 2026. 12. 19. 12:23:52
- `gsc-performance-3m-queries-2026-12-21.png` — 실적 3개월 검색어: 클릭 2 · 노출 84 · CTR 2.4% · 순위 12.3, 검색어 8개
- `gsc-performance-7d-2026-12-21.png` — 실적 7일(12-13~12-19): 클릭 1 · 노출 1 · CTR 100% · 순위 6, `wonback` 1/1
- `gsc-performance-3m-pages-2026-12-21.png` — 실적 3개월 페이지: `/` 1/83, `about.html` 1/1

## 6. 다음 회차 확인

- `retainer-floor/guide/` 색인 생성 여부 (크롤링 후 보류, 변동 없음).
- 페이지 색인 보고서가 12-20 요청 4개(layoutqa/·terms.html·layoutqa/privacy·localeproof/privacy)를 반영해 10/11로 갱신되는지.
- 실적 7일 창이 12-20~21으로 이동할 때 노출·클릭이 0으로 돌아가는지 / 새 노출이 생기는지.
