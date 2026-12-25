# T-343②③ WonBack 계산기 환급률 `%` 실측 → rq-doking3-serp-ctr 최종 문안 확정 · 12-24 48h 2차 수정 라이브 확인 · 회귀 16/16

`R-2026-12-25-1000` 회차 `T-343` 중 마감 전 처리분(②·③). **공개 페이지 수정 0건**(승인 대기 결재 6건 모두 `blocked` 유지 · `index.html`·공개 자산 변경 없음 · RapidAPI 설정 변경 0).

## 1. T-343② 계산기 출력 `%` 실측 (2026-12-25 10:09~10:10 KST, 라이브)

| 항목 | 값 |
| --- | --- |
| 대상 | `https://rh9ak9dnj-svg.github.io/` (WonBack 루트 · 라이브 `index.html` md5 `4e8463df861364079ec2458416e7c7db` = 저장소 HEAD `index.html` 과 일치) |
| 실행 | 원격 브라우저(Chrome, exit KR)로 라이브 페이지 열고 «Amount on receipt 1 in Korean won» 에 `50000` 입력 · 기본 환급 방식 `Refund at the store` · USD rate 1350 그대로 |
| 계산기 출력 | **Estimated refund `₩3,000`** · ≈ $2.22 · You paid `₩50,000` · VAT inside `₩4,545` · **Your rate `6.0%`** |
| 영수증별 내역 | `Receipt 1 · ₩50,000` → `₩3,000` · **`6.0% of what you paid · refund at the store`** · 다음 구간 안내 `Spend ₩25,000 more on this receipt (₩75,000) and the refund becomes ₩5,000 (+₩2,000).` |
| 라이브 스크립트 | `assets/app.js` md5 `fe7ea3beba67220cf98945f2110171cd` = 로컬과 일치 · `resultEls.rate.textContent = t.paid > 0 ? pct(t.effectiveRate) : '—'` · `function pct(n) { return n.toFixed(1) + '%'; }` (44행) · 라이브 `assets/calc.js?v=1215` 로드 |
| 증거 캡처 | `office/keyring/assets/wonback/wonback-calc-50000-rate-2026-12-25.png` (결과 카드 451×643, 계정·개인정보 요소 없음) |

**판정: 계산기 출력에 환급률 `%`가 실제로 표시된다.** 금액(₩3,000) 옆 «Your rate» 칸에 `6.0%`, 영수증별 내역에도 `6.0% of what you paid` 가 나온다. 따라서 T-339 §5에서 미검증으로 남긴 "계산기 출력이 실제 환급률(%)을 보여주는지" 항목은 **예**로 확정되고, 권장안 A의 description 중 `refund percentage you actually get back` 표현을 그대로 확정한다(문구 수정 없음).

## 2. rq-doking3-serp-ctr 최종 문안 (승인 시 적용 · 변경 없음)

### 권장안 A — 확정

| 필드 | 전 (현행 `index.html` HEAD `4e8463df`) | 후 (최종 확정) | 자수 | 폭(px) |
| --- | --- | --- | ---: | ---: |
| `<title>` | `Korea Tax Refund Calculator (2026): What You Get Back` | **`South Korea Tax Refund Calculator 2026: What You Get Back`** | 53 → 57 | 536 → 584 |
| `<meta name="description">` | `Enter each receipt and see the refund you actually get in Korea — after the ₩15,000 minimum, the in-store caps and the operator fee. Free, no sign-up.` | **`Enter a receipt: refund percentage you actually get back in Korea — ₩15,000 minimum, store caps and operator fee applied. Free, no sign-up.`** | 150 → 139 | 963 → 904 |
| `og:title` · `twitter:title` | `Korea Tax Refund Calculator (2026)` | `South Korea Tax Refund Calculator 2026` | 34 → 38 | 338 → 386 |
| `og:description` · `twitter:description` | `Enter each receipt and see the refund you actually get in Korea, with the in-store caps and tier jumps applied.` | 새 `meta description` 과 같은 문장 | — | — |
| `<h1>` | `Korea tax refund calculator: what you actually get back` | **변경 없음** | — | — |

- 폭 측정: Liberation Sans( Arial 호환 메트릭 ), 제목 Bold 20px·설명 Regular 14px `getlength()` 반올림 — T-339 표와 같은 기준으로 재측정해 536→584 · 963→904 · 534 · 899 를 그대로 재현했다. (T-339 표의 `og:title` 자수 37은 38의 오기 — `South Korea Tax Refund Calculator 2026` = 38자.)
- 설명 904px ≤ Google 데스크톱 한도(~920px). `refund percentage` 는 §1 실측(`Your rate 6.0%`, `6.0% of what you paid`)으로 사실 확인됨.

### 대안 B (제목 폭 여유 70px)

| 필드 | 후 (대안) | 자수 | 폭(px) |
| --- | --- | ---: | ---: |
| `<title>` | `South Korea Tax Refund Calculator: What You Get Back` (연도 생략) | 52 | 534 |
| `<meta name="description">` | `Enter a receipt to see the refund percentage you actually get back in Korea — after the ₩15,000 minimum, store caps and operator fee. Free.` ("no sign-up" 생략) | 139 | 899 |

### 승인 시 적용 순서 (변동 없음)

① `index.html` `<head>` 문자열 4곳 교체(`<title>`, `<meta name="description">`, `og:title`/`twitter:title`, `og:description`/`twitter:description`) → ② `python3 office/check_all.py`·`git diff` 로 `<head>` 외 변경 0 확인 → ③ 배포 후 라이브 HTML 새 `<title>`·description 확인 + 회귀 16/16 → ④ 커밋 메시지·카드 completed 에 전/후 기록.

## 3. T-343③ 12-24 48h 2차 수정 라이브 확인 (2026-12-25 10:07~10:12 KST)

| 확인 항목 | 라이브 결과 | 근거 |
| --- | --- | --- |
| `transit-app.js` `"No pass is cheaper"` 분기 | 라이브 `assets/transit-app.js` md5 `04649161b10691a75854eb749a3f6504` = 로컬 · 205행 `'No pass is cheaper at this ride count \u2014 pay per ride'` 존재 · 회귀 C7(패스 없음)이 라이브에서 same 문구 확인 | `curl` 200 · 회귀 로그 C7 2행 |
| 공개 페이지 인라인 SVG favicon (`404` 0건) | 라이브 200 응답 페이지 8곳 모두 `<link rel="icon" href="data:image/svg+xml,…">` 1개 확인 — `404.html` · `climate-card.html` · `layoutqa/index.html` · `layoutqa/privacy.html` · `layoutqa/terms.html` · `localeproof/privacy.html` · `privacy.html` · `terms.html` (+ `index.html`, 기존분) → 12-24 a9ca713 이 추가한 7개 페이지 전부 반영, `favicon.ico` 별도 요청 없음 | 각 페이지 HTTP 200 · grep `rel="icon" href="data:image/svg+xml` = 1 |
| `climate-card` sitemap `lastmod` | 라이브 `sitemap.xml` climate-card.html 항목 `<lastmod>2026-12-24</lastmod>` | `curl` |
| 회귀 테스트 16/16 | **16/16 통과** (exit 0) — 320px 넘침 0 · 텍스트 200% 넘침 0 · 표 내부 0 · 경계 5,999,999→₩480,000 / 6,000,000→₩490,900 · FAQPage 9문항 · C6 동률 안내/break-even · C7 복사 문구 2건 | `regression-16-live-2026-12-25.log` · `.json` |

- 회귀 로그: `office/keyring/assets/wonback/regression-16-live-2026-12-25.log`
- 회귀 JSON: `office/keyring/assets/wonback/regression-16-live-2026-12-25.json` (rows 20 = 판정 16 + 참고 4, `ok: true`)

## 4. T-343 상태 (④)

- `guide-boost`: D+1 승인 대기 (결정 없음 — 공개 수정 0)
- `serp-ctr`: 승인 대기 (최종 문안 확정 — §2, 공개 수정 0)
- 결재 6건(`rq-doking3-creator` · `pa06` · `wfperm` · `deprecatedplan` · `guide-boost` · `serp-ctr`) 모두 `blocked` 유지
- `T-343` ① RapidAPI 12-25 11:05 scheduled 행 확인은 11:15 후속 예약 작업이 처리 → 카드 `ack.items.T-343 = in_progress`
- `A-99`(10:07) Gmail 최근 24시간 8통(AliExpress 광고 4·주문 후기 3·Meta 계정 알림 1) · NAVER 12-24~25 15통(네이버페이 4·쿠팡 2·금융결제원·Riot·오늘의집 2 등) — **도킹3 관련 심사·반려·정산·보안 변동 0**
