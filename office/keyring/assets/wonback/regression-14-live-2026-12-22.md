# WonBack 회귀 14/14 라이브 실측 로그 — 2026-12-22 (T-323 · `dd51ede` 후속)

`dd51ede`(12-22 12:01:55)로 신설한 C6 2검사를 포함해 WonBack 회귀 스크립트 전체(14검사)를 **라이브**에 대해 직접 실행한 기록이다. 12:00 검수(도킹1)는 `libcups.so.2` 부재로 회귀 전체를 재현하지 못하고 코드·라이브 마커로만 확인했는데, 이번 실측으로 14/14 통과를 문서·로그·JSON 으로 남긴다.

- 실행: **2026-12-22 12:23:03 ~ 12:23:13 KST** (약 10초) · 종료 코드 **0**
- 대상: 라이브 `https://rh9ak9dnj-svg.github.io/` (`index.html`·`climate-card.html`, HEAD `c6965d5` 시점의 배포본 — `dd51ede` 변경 포함)
- 스크립트: `office/keyring/assets/wonback/regression.py` (마지막 변경 `dd51ede` 12-22 12:01:55, C6 2검사 신설로 12→14)
- 결과 파일: `regression-14-live-2026-12-22.json`(18행 = 판정 14 + 참고 4) · `regression-14-live-2026-12-22.log`(원문 출력)
- 실행 명령(이 작업 환경 — 공유 라이브러리를 `.verify/sysroot` 에서 넘김):

```bash
WONBACK_CHROME=/workspace/.verify/browsers/chromium-1148/chrome-linux/chrome \
LD_LIBRARY_PATH=/workspace/.verify/sysroot/usr/lib/x86_64-linux-gnu:/workspace/.verify/sysroot/lib/x86_64-linux-gnu \
python3 office/keyring/assets/wonback/regression.py --json office/keyring/assets/wonback/regression-14-live-2026-12-22.json
```

## 1. 결과 — 14/14 통과

| # | 검사 | 결과 | 실측값 |
|---|---|---|---|
| 1 | C1 index @320px | ✓ | 0px 넘침 (clientWidth 320) |
| 2 | C1 climate-card @320px | ✓ | 0px 넘침 (clientWidth 320) |
| 3 | C2 index @320px 200% | ✓ | 0px 넘침 (clientWidth 320) |
| 4 | C2 climate-card @320px 200% | ✓ | 0px 넘침 (clientWidth 320) |
| 5 | C3 경계 5,999,999 | ✓ | 환급 ₩480,000 · 안내 ‘₩10,900’ 포함 |
| 6 | C3 경계 6,000,000 | ✓ | 환급 ₩490,900 · 안내 없음 |
| 7 | C4 index FAQPage JSON-LD | ✓ | FAQPage 9문항이 화면 FAQ 와 일치 |
| 8 | C4 climate-card FAQPage JSON-LD | ✓ | FAQPage 9문항이 화면 FAQ 와 일치 |
| 9 | C5 index @320px | ✓ | 5개 표 · 최대 0px · 1열 카드 |
| 10 | C5 index @320px 200% | ✓ | 5개 표 · 최대 0px · 1열 카드 |
| 11 | C5 climate-card @320px | ✓ | 3개 표 · 최대 0px · 1열 카드 |
| 12 | C5 climate-card @320px 200% | ✓ | 3개 표 · 최대 0px · 1열 카드 |
| 13 | **C6 계산기 동률 안내** (신설) | ✓ | `Either way costs the same` · `Same price either way` ₩0 · 안내 `The pass and paying per ride come to the same total for this stay…` |
| 14 | **C6 break-even note** (신설) | ✓ | 시내버스 3% · 마을버스 29% (옛 `Add 30%` 문구 없음) |

참고 행 4개(판정 제외): index·climate-card @360px·390px 200% 모두 0px 넘침.

원문 마지막 줄:

```
✓ WonBack 회귀 14/14 통과 — 320px 넘침 0px · 텍스트 200% 넘침 0px · 표 내부 넘침 0px · 환급 경계 5,999,999→₩480,000 / 6,000,000→₩490,900 · FAQPage 9문항
```

## 2. `dd51ede`(12-22 12:01:55) 수정 전후 — 5호 WonBack climate-card

대상 파일: `climate-card.html` · `assets/transit-app.js` · `office/keyring/assets/wonback/regression.py` (3파일 +42/−4)

### 2.1 할증 문구 (`climate-card.html` break-even 안내)

| | 문구 |
|---|---|
| 수정 전 (`dd51ede^`) | `Break-even column: price ÷ (days × ₩1,550 subway base fare). Add 30% to the count if you would pay with a bus at ₩1,500 instead. Youth 7-day pass: ₩13,000.` |
| 수정 후 (`dd51ede`) | `… If you would pay the Seoul city bus fare (₩1,500) instead, add 3% to the count; for a village bus (₩1,200), add 29%. Youth 7-day pass: ₩13,000.` |

- 산식 확인: 1,550 ÷ 1,500 = 1.0333 → **+3%**(+3.3%) · 1,550 ÷ 1,200 = 1.2917 → **+29%**(+29.2%). 옛 한 줄 `Add 30%` 는 어느 요금에도 맞지 않았다.
- 스크립트 버전: `transit-app.js?v=1220` → **`?v=1222`**.

### 2.2 계산기 동률(₩0) 안내 (`assets/transit-app.js`)

| 조건: 5일 · 하루 2회 · 시내버스 ₩1,500 · 기후동행카드 · T-money 보유 → 패스 ₩15,000 = 회당 ₩15,000 | 수정 전 | 수정 후 |
|---|---|---|
| save-label | `T-money is cheaper by` | `Same price either way` |
| save-amount | `₩0` | `₩0` |
| verdict | `Pay per ride instead` | `Either way costs the same` |
| verdict-note | `A pass still leaves you paying for some days, and the extra rides do not cover it.` | `The pass and paying per ride come to the same total for this stay. Take the pass if you would rather stop counting rides.` |
| 복사용 요약 문장 | `Cheaper paying per ride by ₩0` | `Same total with the Climate Card or paying per ride` |

- 추가 분기: 카드비 포함 T-money가 더 싼 경우(패스만, `tmoneyDays 0`) 안내를 `With the card fee included, the pass costs more than tapping your card for every ride at this ride count.` 로 바꿔, 패스 일부 누락을 뜻하는 옛 문구가 뜨지 않게 했다.

### 2.3 회귀 검사 신설

- `regression.py` 에 `check_calculator_tie`(C6 계산기 동률 안내) + `C6 break-even note` 2검사 추가 → 판정 검사 **12 → 14**. 위 §1 13·14행이 이 두 검사다.

### 2.4 라이브 반영 확인 (12-22 12:22 KST, curl)

- `https://rh9ak9dnj-svg.github.io/climate-card.html` — HTTP 200 · 37,907B · `transit-app.js?v=1222` · `add 3% to the count; for a village bus (₩1,200), add 29%` · `Add 30% to the count` **0회**
- `https://rh9ak9dnj-svg.github.io/assets/transit-app.js` — HTTP 200 · 11,147B · `Same price either way` 1회 · `Either way costs the same` 1회

## 3. `1ab057d`(12-22 12:16:27) 48h 업데이트 — 3호 Invoice Core API 전후 수치

증거 문서: `office/keyring/assets/invoice-api/rapidapi-healthcheck-evidence-2026-12-22.md` (캡처 9장 동봉) · 코드·문서 커밋 `global-invoice-api@4bed5b6`(docs/deploy.md §9.9 · README)

| 항목 | 수정 전 | 수정 후 |
|---|---|---|
| 12-22 11:05 scheduled Health check | **Failed 716ms** — `Http.get` 714.35ms `502 Bad Gateway` (`x-render-routing: no-deploy`, date 02:05:00 GMT) · 실행 `testexecution_799fedd1-6a17-4e3c-b0c9-76103edbd1ed` | 테스트 플로우 `Http.get /health`(apiResponse) → **`Http.get /health` 1회 재시도**(apiResponse2, 60초 승계) → `Assert apiResponse2.status == "200"` |
| 12-22 12:11 콜드 수동 실행 (15분 무트래픽) | (같은 조건 재현) 1차 `Http.get` **502 550.74ms** | 2차 `Http.get` **200 23,496.15ms** → Assert 통과 → **Success 24,049ms** (`testexecution_2778d90f-1eb7-4e13-882e-3672ceecb5d1`) |
| Hub Listing Health Check Status | FAILURE (12-22 11:05:01) | **SUCCESS** (12-22 12:11:30) |
| 공개 Test 배지 | 42%(12-20) → **35%**(8/23, 12-22 11:58) | **38%**(9/24, 12-22 수동 실행 뒤) |
| Popularity / Service Level / Latency | 8.8 / 100% / 810ms | 변동 없음(공개 리스팅 문구·플랜 무변경) |
| 11:46 직접 실측(원인 확인) | 첫 `GET /health` 502 0.29초(223,038B) → 다음 `GET /demo` 200 22.05초 | — |

## 4. 이번 실측에서 바뀐 공개 파일

- **없음(0건).** `retainer-floor/guide/index.html` = `eb9ef8c`(12-21 12:20:22 도킹2) · `about.html` = `02962d0`(12-19) · 루트 `index.html` = `f64dfa9`(12-16) 그대로. 라이브 guide md5 `2d2d556d6ba829737f34c641d4b0c644` = 저장소 파일 md5. `rq-doking3-guide-boost` 는 대표님 승인 전(decisions에 결정 없음)이라 범위 A·B·GSC 색인 요청 0건.
