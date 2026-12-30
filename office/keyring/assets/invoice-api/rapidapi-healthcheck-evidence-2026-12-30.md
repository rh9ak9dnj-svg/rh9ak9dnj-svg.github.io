# T-383 ① — 12-30 11:05 scheduled Health check **2행 모두 Failed**(502 `no-deploy` ×4, 2,709 ms·1,340 ms) · 중복 트리거 재발(2행) · Hub Listing Health FAILURE · 공개 Test **75%** (18/24) (2026-12-30)

2026-12-30 11:17~11:25 KST, 원격 브라우저(Chrome, exit KR, 기존 로그인 세션)로 RapidAPI Studio → Invoice Core API → Tests → Results / Hub Listing → General, 그리고 공개 리스팅을 확인했다. 11:15 회차의 일회성 점검이다(정기 48h 회차는 12-30 11:43).

## 1. 12-30 11:05 scheduled Health check [확정 — Studio Results·Execution Report]

Results 표에서 `Today at 11:05 AM` 행은 **2행**이고 **둘 다 Failed**다. 두 행 모두 1차·2차 `Http.get` 이 502(`x-render-routing: no-deploy`)로 즉시 실패했다.

| 항목 | 실행 #1 | 실행 #2 |
|---|---|---|
| 실행 | Today at 11:05 AM · scheduled · complete · (none) · N. Virginia | Today at 11:05 AM · scheduled · complete · (none) · N. Virginia |
| 결과 | **Failed · 2,709 ms** | **Failed · 1,340 ms** |
| 실행 ID | `testexecution_6f595db8-305e-4507-a09f-0edb6e5984ae` (Timeout 300,000 ms) | `testexecution_423a0b05-a993-41dc-9e35-f5b26d40a878` (Timeout 300,000 ms) |
| 스텝 1 `Http.get` | **1,987.01 ms — 502 Bad Gateway** · `GET https://invoice-core-api.onrender.com/health` | **757.05 ms — 502 Bad Gateway** · 같은 GET |
| 스텝 1 응답 헤더 | `date: Wed, 30 Dec 2026 02:05:11 GMT` · `content-type: text/html; charset=utf-8` · `rndr-id: 15393150-38d0-4b21` · **`x-render-routing: no-deploy`** · `cf-cache-status: DYNAMIC` · `server: cloudflare` · `cf-ray: a71d7a5e0b1db262-IAD` | `date: Wed, 30 Dec 2026 02:05:09 GMT` · `content-type: text/html; charset=utf-8` · `rndr-id: 4d951572-92e3-4978` · **`x-render-routing: no-deploy`** · `cf-cache-status: DYNAMIC` · `server: cloudflare` · `cf-ray: a71d7a57e9342ade-IAD` |
| 스텝 2 `Http.get` | **719.16 ms — 502 Bad Gateway** | **579.54 ms — 502 Bad Gateway** |
| 스텝 3 `Assert.equals` | 0.02 ms — 실패 `apiResponse2.status` is "502" (number), expected "200" (string) | 0.01 ms — 같은 실패 |
| 위치 | N. Virginia (어제 12-29 1행 Successful 13,818 ms) | 〃 |

| 항목 | 실측값 |
|---|---|
| Hub Listing → General → Health Check Status | **FAILURE** · 툴팁 `Last health check test execution: 2026. 12. 30. 오전 11:05:13` · Health Check URL `/health` · Save/Discard 비활성(미저장 변경 0) |
| Schedule | 설정 편집·변경 0 (12-28 확인 `Every 1440 minutes` 1개 그대로) |
| 같은 날 11:25:45 KST 직접 GET `/health` | **200 OK · 15.59 s** · `rndr-id: f66a459e-268f-4869` · `x-render-origin-server: uvicorn` · `cf-ray: a71d9821d9e72304-SEA` · 본문 `{"ok": true, "engine": "invoice-core/0.1.0", "version": "0.1.0", "time": 1798597545}` |

- **행 수 = 2행(중복 트리거 재발)**: 12-26·12-27·12-28·12-29 **4일 연속 1행** 뒤 12-30 에 2행이 다시 찍혔다. 두 행의 스텝 1 `date` 는 02:05:09 UTC·02:05:11 UTC(11:05:09·11:05:11 KST)로 2초 간격. 스케줄은 1개 그대로다.
- **502 원인(추정)**: 두 행 모두 1차·2차 `Http.get` 이 502(`x-render-routing: no-deploy`)로 대기 없이 즉시 실패(1차 0.76~1.99초 · 2차 0.58~0.72초). 12-24 처럼 1차 502 뒤 2차가 15초 대기해 200을 받은 경우와 달리, 오늘은 재시도 스텝도 곧바로 502 를 받아 실패했다. 같은 날 11:25:45 KST 직접 호출은 15.59초 콜드 웨이크 뒤 200 OK 를 받아 서비스 자체는 정상이다.
- 이번 확인에서 아무것도 저장하지 않았다(공개 리스팅·Docs·테스트 플로우·스케줄 수정 0).

## 2. 공개 리스팅 지표 [확정 — 11:25 KST 화면]

| 지표 | 12-29 11:19 | **12-30 11:25** | 변화 |
|---|---:|---:|---:|
| **Test 배지** | 78% | **75%** | **−3%p** |
| Latency | 562 ms | **562 ms** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Popularity | 8.8 | **8.8** | 그대로 |
| 평점 | 0 (0) | **0 (0)** | 그대로 |

- 플랜 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO` 그대로(수정 0) · 구독자 1(BASIC) · Provider info 다이얼로그 닫힘.
- **§14-3 예측 83% (19/23) 빗나감 → 실측 75% (18/24)**: 12-16 Failed 1건 창 이탈(−1/1) → 18/22, 오늘 Failed 2건 진입(+0/2) → 18/24 = 75.0% → 배지 75%. §14-4 의 네 시나리오(1행 성공 83% · 2행 모두 성공 83% · 1성공 1실패 79% · 1행 실패 78%)에 없던 **「2행 모두 실패」 = 75%** 경우다.
- `t379-rolling14-verify.py` 재실행: 44행(성공 27·실패 17) · 관측 17점 **17/17 적중** · 직접 창 합산 = 증분 재귀 전 지점 일치 · **exit 0**.
- 남은 실패(14일 창 12-17~12-30) 6건: 12-17 2 · 12-18 1 · 12-22 1 · 12-30 2. 12-30 실패 2건이 창을 떠나는 **01-13** 에 100% 도달 예정(§15-4 궤적표).

## 3. 판정 — 중복 트리거 「해소」 판정 철회 · 지원 문의 발송 0 유지

- 4일 연속 1행 뒤 12-30 **2행 재발** → tracker `§11` 의 「해소」 판정을 **철회**하고 미해결 중복 트리거로 되돌린다. `T-347` 문의 초안은 **발송 없이 보관**(Drive `1vdNI0XepMftkDrYywjQJ3fjViJynT1b9`), 새 `rq-doking3-rapidapi-support` 상정 **0**, `requests 7` 유지.
- 다만 12-30 실패는 중복 트리거만의 문제가 아니라 두 행 모두 502 `no-deploy` 였고, 11:25 직접 호출은 200(15.59초)이었다 — 콜드 웨이크 실패 [추정].
- 스케줄·공개 리스팅·Docs·테스트 플로우 **수정 0건**. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm`·`rq-doking3-wonback-edge` 미승인 유지(decisions 신규 0, 마지막 `d-1219-003`).
- `T-383` done 마감(작업 커밋 뒤 ack 갱신).

## 4. 증거 파일 (A-95·A-98 — 상단 계정 헤더·아바타·Provider 이름 잘라 저장)

| 파일 | 내용 | 크기·md5 |
|---|---|---|
| `rapidapi-healthcheck-results-2026-12-30.png` | Results 표 — Today at 11:05 AM 2행 모두 Failed(2,709 ms·1,340 ms) + 어제~지난주 Successful 행 | 368,169B · `269f8ef045390cf0ac740db991fe6034` |
| `rapidapi-healthcheck-exec-report-2026-12-30-row1-headers.png` | 실행 #1 Execution Report — 2,709 ms·ID `…6f595db8…`·스텝 1 1,987.01 ms 502 헤더(`x-render-routing: no-deploy`)·스텝 2 719.16 ms 502·Assert 실패 | 196,987B · `3da9a195ceb799fd60daec3cb168fdd6` |
| `rapidapi-healthcheck-exec-report-2026-12-30-row2-headers.png` | 실행 #2 Execution Report — 1,340 ms·ID `…423a0b05…`·스텝 1 757.05 ms 502 헤더(`no-deploy`)·스텝 2 579.54 ms 502·Assert 실패 | 197,034B · `73a95f5ef7d9f0b8d6bf6859436a6c44` |
| `rapidapi-hublisting-healthcheck-failure-2026-12-30.png` | Hub Listing General — Health Check Status **FAILURE**·툴팁 `2026. 12. 30. 오전 11:05:13`·Health Check URL `/health`·Save/Discard 비활성 | 104,123B · `47b47b56f15df5a29dd15a418fe4c9f0` |
| `rapidapi-public-listing-metrics-plans-2026-12-30.png` | 공개 리스팅 — `75% Test`·8.8 Popularity·100% Service Level·562ms Latency·평점 0·플랜 3줄 | 65,492B · `0868edb7d5aa28fc3d25b4f49667d96e` |

## 5. 다음에 이어서 할 일

1. 12-30 11:43 48h 회차: 이 절 반영 뒤 별도 실행. 12-31 11:05 scheduled 1행 Successful 가정 19/23 = 82.6% → 83%(2행 모두 성공도 83%, 1성공 1실패 79%, 1행 실패 78%, 2행 모두 실패 75%).
2. `rq-doking3-rapidapi-support`(중복 트리거 문의) 발송 여부는 대표님 결재 대기 — 12-30 2행 재발로 근거는 오히려 강해졌다.
3. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm`·`rq-doking3-wonback-edge` 승인/권한이 오면 해당 실행.
