# T-318 — `retainer-floor/guide/` 완결 아티클 보강 0원 결재 상정 · `12-19` 재크롤 이후 GSC 재확인 (2026-12-22 오전)

- 실측: 2026-12-22 10:08~10:30 KST · GSC 속성 `https://rh9ak9dnj-svg.github.io/`(사이트 소유 Google 계정 세션, `/u/1`) · 저장소 `git` 이력(12-17~12-22) · 라이브 HTML 정적 점검
- 직전 기록: `t314-analysis-2026-12-21.md`(T-314, 12-21 12:17~12:45), `indexing-perf-2026-12-21.md`(T-310)
- 회차: `R-2026-12-22-1000` · 인박스 `T-318`(마감 `12-22 18:00`)
- 메일 점검(A-99, 12-22 10:09~10:12): 최근 24시간 Gmail 7건·네이버 메일함 12건 — **도킹3 제품 심사·반려·정산·보안 변동 0건**. Gmail 의 `Store application status — Tessellate Studio` 스레드(4통)는 대표님이 12-21 18:15 직접 보낸 Creative Fabrica 문의 후속(회신 없음)으로 도킹3 제품 아님. 나머지는 Trip.com·AliExpress·Agoda 광고성, 네이버는 쿠팡 결제·배송 알림·CGV·알바천국 등.
- 제약: **공개 페이지·사이트 파일 수정 0건** · AdSense 미신청·`ads.txt` 무변경 · 기존 결재 대기 4건(`rq-doking3-creator`·`rq-doking3-pa06`·`rq-doking3-wfperm`·`rq-doking3-deprecatedplan` = Q-01~Q-04) **blocked 유지·미실행**

---

## 1. `git log` 충돌 점검 (수정 전 기준선)

| 파일 | 마지막 커밋 | 비고 |
|---|---|---|
| `retainer-floor/guide/index.html` | **`eb9ef8c`** 2026-12-21 12:20:22 +0900 도킹2 — "retainer-floor: add ZIP 4-item, one-time & 30-day refund notice to CTA and update sitemap" | T-314 분석본이 본 기준선. 변경 9줄(CTA 문구·수정일) |
| `retainer-floor/index.html` | `eb9ef8c` 2026-12-21 12:20:22 도킹2 | 동일 커밋 |
| `sitemap.xml` | `eb9ef8c` 2026-12-21 12:20:22 도킹2 | guide `lastmod` 12-21 |
| `about.html` | `02962d0` 2026-12-19 12:37:20 도킹3 (T-295) | WonBack 서브페이지 내부 링크 |
| `/index.html` (WonBack `/`) | `f64dfa9` 2026-12-16 12:00:19 도킹3 | 사실 재검증 |

- **`eb9ef8c` 이후 `retainer-floor/`·`about.html`·루트 `index.html` 를 건드린 커밋 0건** (`git log eb9ef8c..HEAD -- retainer-floor/ about.html index.html` 출력 없음, 12-22 10:10 기준 `HEAD 3cfe147`).
- 이번 회차 다른 에이전트 지시와 겹침 없음: 도킹1 `T-316`(리틀리 배지·프로필), 도킹2 `T-317`(노션 7호·검로드), 도킹4 `T-319`·`T-320`(pa31·pa32·3호 카테고리) — **어느 인박스에도 `retainer-floor`·`guide`·WonBack 수정 항목 없음**.
- A-96: `rq-doking3-guide-boost` 는 `office/decisions/*.jsonl`·기존 requests 어디에도 쓰이지 않은 새 id.
- **기준선 수치(`eb9ef8c` 뒤, 12-22 10:10 정적 점검)**: `<article>` 본문 **598단어 / 3,506자**(T-314 측정 기준, 재측정 591단어 — 토크나이저 차) · H2 6 · H3 4 · 표 1 · FAQ 0 · img 0 · **외부 링크 9개**(Gumroad 5: 무료 키트 2·워크북 1·Freelancer 1·스토어 1 / Notion 4: 템플릿 2·`@kingsearch` 2) · **CTA 박스 2개**(본문 끝 `.cta` 2열) · **meta description 185자** · `dateModified`·`og:article:modified_time` 모두 2026-12-21 · canonical self · robots `index,follow,max-image-preview:large`.

---

## 2. GSC 재확인 (12-22 10:12~10:23 KST · 최종 업데이트 "3시간 전" · 데이터 2026-11-26~12-20)

### 2.1 실적 — `12-19 12:19` 재크롤 이후 회복 여부

- **3개월(2026-11-26 ~ 12-20)**: 클릭 **2** · 노출 **88** · CTR **2.3%** · 평균 게재순위 **12** — 직전(T-314, 11-26~12-19) 2클릭·84노출·2.4%·12.3 → **노출 +4(12-20), 클릭 0**.
- **7일(2026-12-14 ~ 12-20)**: 클릭 **1** · 노출 **5** · CTR **20%** · 평균 게재순위 **6.8** — 직전 7일(12-13~12-19) 1클릭·1노출 → **노출 +4**. 일별: 12-14~12-18 0/0 · **12-19 1클릭·1노출** · **12-20 0클릭·4노출**. 검색어 표시분: `wonback` 1클릭·2노출(나머지 3노출은 익명 검색어).
- **해석(사실/추정 구분)**: 12-19 재크롤 뒤 첫 이틀(12-19·12-20)은 12-19의 브랜드 1클릭·1노출과 **12-20의 노출 4(브랜드 `wonback` 1 + 익명 3)·클릭 0**이 전부다. 3개월 합계 84→88(+4)은 전부 12-20 몫. 익명 3노출은 검색어가 가려져 비브랜드인지 확인할 수 없고 하루치 표본이라, **"노출 회복"으로 단정하지 않는다 — 0클릭·1일 표본, 12-21 데이터는 아직 미반영(또는 갱신 전)**. 다음 회차(12-23)에 12-21~22 데이터로 재판정.
- 3개월 검색어 상위 8개 합 **23노출** — `wonback` 2 · `tax refund korea calculator` 7 · `south korea tax refund calculator` 6 · `tax refund korea how much` 3 · `korea tax refund percentage` 2 · `korea tax refund table` 1 · `south korea tax refund percentage` 1 · `olive young tax refund calculator` 1 (2+7+6+3+2+1+1+1 = 23, `gsc-performance-3m-2026-12-22.png` 8행 재합산). 비브랜드 21노출(`wonback` 제외)은 전부 12-04 이전분으로 클릭 0 그대로.
  - **정정(12-22 T-323)**: 초판 문장은 "상위 8개 합 22노출(직전 21 + `wonback` 1)"이었다. 캡처 8행을 다시 합산하니 `wonback` 노출이 2(클릭 1)로, 합계는 1건 많은 **23노출**이고 비브랜드 합도 20이 아니라 21이다(12-21 `t314-analysis-2026-12-21.md` 의 22노출은 그날 캡처의 `wonback` 1 기준으로 맞는 값이라 그대로 둔다). 합계 차이 1건은 결론(0클릭·1일 표본이라 회복 단정 보류)에 영향 없다.
- 캡처(상단 오른쪽 계정 아바타 영역 검게 가림 — A-95·A-98): `gsc-performance-3m-2026-12-22.png` · `gsc-performance-7d-2026-12-22.png`

### 2.2 페이지 색인 보고서 — 12-20 요청 4건 반영 여부

| 항목 | T-314 (12-21 12:20) | 이번 (12-22 10:12) | 판정 |
|---|---|---|---|
| 최종 업데이트 | 26. 12. 18. | **26. 12. 18.** | 그대로 |
| 색인 생성됨 / 색인 생성되지 않음 | 6 / 1 | **6 / 1** | 그대로 |
| 색인 생성됨 목록 (최종 크롤링) | 6개 모두 2026. 12. 19. | **같은 6개, 모두 2026. 12. 19.** (`/retainer-floor/`·`/terms.html`·`/privacy.html`·`/about.html`·`/`·`/climate-card.html`) | 동일 |
| 미색인 사유 | 크롤링됨 - 현재 색인이 생성되지 않음 · Google 시스템 · 유효성 검사 시작되지 않음 | **동일 1건** | 그대로 |

- **결론: 12-20 요청 4건(`layoutqa/privacy.html`·`localeproof/privacy.html`·`layoutqa/`·`layoutqa/terms.html`)은 아직 보고서에 반영되지 않았다 — 색인 10 / 미색인 1 로 갱신되지 않음(6/1 그대로).** 보고서가 12-18 기준에서 갱신을 기다리는 상태다(URL 검사 기준 10/11 은 T-310·T-306 실측 그대로).
- 캡처: `gsc-pages-2026-12-22.png`(페이지 색인 보고서) · `gsc-indexed-list-2026-12-22.png`(색인 생성됨 6개 목록)

### 2.3 `retainer-floor/guide/` URL 검사 1회 (12-22 10:23)

- 판정: **"URL이 Google에 등록되어 있지 않음"** · 페이지 색인 생성: **"크롤링됨 - 현재 색인이 생성되지 않음"** (12-21 T-314와 동일, 변화 없음)
- 최근 크롤링 **2026. 12. 19. 오후 12:23:52** · Googlebot 스마트폰 · 크롤링 허용 예 · 페이지 가져오기 성공 · 색인 생성 허용 예 · 사용자 선언 표준 URL = Google 선택 표준 URL = `https://rh9ak9dnj-svg.github.io/retainer-floor/guide/`
- 색인 생성 요청 버튼은 **누르지 않음**(보강 배포 뒤 재요청 순서, 이번 회차 실행 0).
- 캡처: `gsc-guide-inspect-2026-12-22.png`

---

## 3. 0원 결재 상정 — `rq-doking3-guide-boost` (승인 전 공개 파일 수정 0건)

T-314 보강안(§1.3)과 경쟁 비교표의 '우리가 없는 요소' 중 0원 즉시 가능분을 한 건으로 묶는다. **둘 다 0원·공개 페이지 변경이라 대표님 승인 뒤에만 실행한다.**

### 3.1 범위 A — `retainer-floor/guide/` 완결 아티클 승격 + 사이트 안 링크 연결

1. **본문 598 → 1,200단어 이상**
   - (a) **샘플 12개 계정 표**(계정·시간·매출·실효요율·floor·연간 gap) — 계산기·워크북(무료 키트·Agency Retainer Profit OS 샘플 파일)의 기존 숫자를 그대로 옮긴다. 새 주장·새 수치 0. (`Meridian Health`: 1,680시간·$197,007·실효 $117.26 vs floor $139.52 → $37,387/년 등 기존 공개값 범위에서 채운다)
   - (b) **"내 계정 하나로 10분에 구하기"** — 기존 식 3개(`Effective rate = revenue ÷ hours` · `Floor = loaded cost per hour ÷ (1 − margin)` · `Annual gap = MAX(0, floor − effective) × hours`)에 숫자를 넣는 단계별 예시 1개.
   - (c) **`/retainer-floor/` 계산기의 기존 FAQ 5문항을 이 페이지 FAQ 로 이식 + FAQPage JSON-LD 추가** — 질문·답 **문자 그대로 일치**(What is a retainer floor? / Why divide by one minus the margin instead of adding it? / What is an effective hourly rate? / Why use billable hours instead of 2,080 hours per person? / Is this the same arithmetic as the paid workbook?). 기존 Article+BreadcrumbList `@graph` 는 유지.
   - (d) **검증 1문장**: "Re-calculated 21 December 2026 from the sample file; sources listed" — 배포일에 맞춰 `dateModified`·표시 수정일 갱신.
2. **판매 문구 정리**: CTA 박스 **2개 → 본문 끝 1개** · 외부 Gumroad/Notion 링크 **9개 → 3개**(무료 키트·유료 워크북·Notion 1). `/retainer-floor/` 문맥 링크("The four numbers, worked out →")와 푸터 계산기 링크는 유지.
3. **내부 링크 연결**: WonBack `about.html` 의 운영 주체(KingSearch) 소개에 `/retainer-floor/` 와 `/retainer-floor/guide/` 링크를 1개씩 추가 → guide 인바운드 페이지 **1 → 2**, `/retainer-floor/` 인바운드 **0 → 1**(고립된 두 섬 연결). `about.html` 현재 두 도구로 가는 링크 0 확인.
4. **메타 정리**: meta description **185 → 155자 이내**(검색어·혜택 유지). `dateModified`·`og:article:modified_time` 은 12-20 `eb9ef8c` 이후 2026-12-21로 일치 — 배포일로 함께 갱신.
5. **배포 뒤(승인 후)**: GSC URL 검사 → "색인 생성 요청" 1회 → 2~4주 관찰.

### 3.2 범위 B — '우리가 없는 요소' 중 0원 즉시 가능분 (WonBack `/` · `index.html`)

1. **첫 문단 첫 문장 검색어 정합**: 현재 lede 첫 문장 "Add each receipt from your shopping day." 에 정확 검색어 **"Korea tax refund calculator"** 가 없다(title·H1 에는 있음, H1 뒤 바로 lede → 계산기 UI). 첫 문장이 검색어를 직접 받고 계산기 기능을 그대로 설명하도록 1문장 교체(예: "This Korea tax refund calculator applies the ₩15,000 minimum, the in-store refund caps and the refund tiers to each receipt from your shopping day, then shows what you would actually receive — not just the VAT."). 주장·수치 변화 0.
2. **제휴 블록 위치 검토**: 현재 Klook 3카드(`#arrival`) + Trip.com 2카드(`#stay`) 블록이 **계산기 바로 아래·"The short answer" H2 앞**(문서 10,964~16,172자 위치) — 첫 화면 뒤 첫 본문이 제휴 블록인 구조. 본문 핵심 안내(H2 7개) **뒤·FAQ 앞**으로 이동하고 제휴 고지·`rel="sponsored nofollow noopener"` 는 그대로 유지. (제휴 수익 링크는 삭제하지 않고 위치만 옮김 — 최종 위치는 승인 시 확정)
3. 둘 다 공개 변경 0원. AdSense 신청·`ads.txt` 변경은 하지 않음.

### 3.3 비용·효과·한계

- **비용 0원**, 예상 작업 1회차(30~60분, 코드·문서만).
- **효과 한계**: 1주 안 색인을 보장하지 않는다. "크롤링됨-현재 색인이 생성되지 않음" 페이지를 Google 이 다시 크롤할 때 판단 근거(깊이·FAQ·링크·신선도·제휴 비중)를 바꾸는 최소 조치이며, 배포 후 재크롤·관찰 2~4주가 필요하다.
- **승인 전 실행 0건**: 이번 회차 공개 파일 diff 0(이 문서·카드·캡처만 커밋).

---

## 4. 다음 회차 확인 항목

- GSC 실적에 12-21~22 데이터가 반영되는지 — 12-20의 노출 4(익명 3) 이후 회복/이탈 판정.
- 페이지 색인 보고서 최종 업데이트가 12-18 이후로 갱신되어 **색인 10 / 미색인 1** 이 반영되는지.
- `rq-doking3-guide-boost` 대표님 승인 여부 → 승인 시 3.1·3.2 실행(공개 변경) 후 URL 검사·색인 요청.
- `retainer-floor/guide/` 재크롤·색인 상태 변화.
- 공개 변경 0건 · AdSense 미신청 · 결재 4건 blocked 유지.
