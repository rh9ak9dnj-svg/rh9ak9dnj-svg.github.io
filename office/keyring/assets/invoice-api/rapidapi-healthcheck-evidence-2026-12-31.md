# T-391 ① — 12-31 11:05 scheduled Health check **2행 모두 Successful**(1차 502 `no-deploy` → 2차 200, 15,518 ms·15,304 ms) · 중복 트리거 2일 연속 2행 · Hub Listing Health SUCCESS · 공개 Test **83%** (20/24) (2026-12-31)

2026-12-31 11:16~11:25 KST, 원격 브라우저(Chrome, exit KR, 기존 로그인 세션)로 RapidAPI Studio → Invoice Core API → Tests → Results / Schedule / Hub Listing → General, 그리고 공개 리스팅을 확인했다. 11:15 회차의 일회성 점검이다(정기 48h 회차는 01-01 11:43).

## 1. 12-31 11:05 scheduled Health check [확정 — Studio Results·Execution Report]

Results 표에서 `Today at 11:05 AM` 행은 **2행**이고 **둘 다 Successful**다. 두 행 모두 1차 `Http.get` 이 502(`x-render-routing: no-deploy`)였고, 2차 `Http.get` 이 약 14.7초 콜드 기동 뒤 200을 받아 통과했다.

| 항목 | 실행 #1 (표 첫 행) | 실행 #2 (표 둘째 행) |
|---|---|---|
| 실행 | Today at 11:05 AM · scheduled · complete · (none) · N. Virginia | 〃 |
| 결과 | **Successful · 15,518 ms** | **Successful · 15,304 ms** |
| 실행 ID | `testexecution_35877926-c675-4a2e-b22e-a1bab7c8f7b0` (Timeout 300,000 ms) | `testexecution_f35555dc-339a-4d66-ac8d-776277bf8188` (Timeout 300,000 ms) |
| 스텝 1 `Http.get` | **809.58 ms — 502 Bad Gateway** · `GET https://invoice-core-api.onrender.com/health` | **530.76 ms — 502 Bad Gateway** · 같은 GET |
| 스텝 1 응답 헤더 | `date: Thu, 31 Dec 2026 02:05:12 GMT` · `content-type: text/html; charset=utf-8` · `rndr-id: 5d916447-306e-4ca6` · **`x-render-routing: no-deploy`** · `cf-cache-status: DYNAMIC` · `server: cloudflare` · `cf-ray: a725b7c4bd1b058a-IAD` | `date: Thu, 31 Dec 2026 02:05:12 GMT` · `content-type: text/html; charset=utf-8` · `rndr-id: 4077e3b6-2545-4ae7` · **`x-render-routing: no-deploy`** · `cf-cache-status: DYNAMIC` · `server: cloudflare` · `cf-ray: a725b7c49aeebe7d-IAD` |
| 스텝 2 `Http.get` | **14,670.12 ms — 200 OK** · 본문 `{"ok": true, "engine": "invoice-core/0.1.0", "version": "0.1.0", "time": 1798682727}` | **14,713.95 ms — 200 OK** · 본문 `{"ok": true, "engine": "invoice-core/0.1.0", "version": "0.1.0", "time": 1798682726}` |
| 스텝 2 응답 헤더 | `date: Thu, 31 Dec 2026 02:05:27 GMT` · `content-type: application/json` · `cache-control: no-store` · `rndr-id: 61e186ba-54af-467c` · **`x-render-origin-server: uvicorn`** · `server: cloudflare` · `cf-ray: a725b7c9ddccbe7d-IAD` | `date: Thu, 31 Dec 2026 02:05:27 GMT` · `content-type: application/json` · `cache-control: no-store` · `rndr-id: 938a9988-2015-496c` · **`x-render-origin-server: uvicorn`** · `server: cloudflare` · `cf-ray: a725b7c978dc058a-IAD` |
| 스텝 3 `Assert.equals` | 0.01 ms — 통과 `apiResponse2.status == "200"` | 0.01 ms — 통과 |

| 항목 | 실측값 |
|---|---|
| Hub Listing → General → Health Check Status | **SUCCESS** · 툴팁 `Last health check test execution: 2026. 12. 31. 오전 11:05:27` · Health Check URL `/health` · Save/Discard **disabled**(미저장 변경 0) |
| Schedule (11:25경 화면) | Test Schedules **1개** — 토글 ON · `Every 1 day` · N. Virginia · `(none)` · `+ Add Schedule` 아래 추가 항목 없음 · 편집·변경 0 |
| 같은 날 11:22:38 KST 직접 GET `/health` | **200 OK · 14.43 s** · `rndr-id: 91f76285-f2a5-429d` · `x-render-origin-server: uvicorn` · `cf-ray: a725d0f61d69703b-SEA` · 본문 `{"ok": true, "engine": "invoice-core/0.1.0", "version": "0.1.0", "time": 1798683758}` |

- **행 수 = 2행(중복 트리거 2일 연속)**: 12-30 2행(모두 Failed)에 이어 12-31 도 2행(모두 Successful). 최근 10일(12-22~12-31) 2행 5일(12-22·24·25·30·31) / 1행 5일(12-23·26·27·28·29). 스케줄은 1개 그대로다.
- **오늘의 502 양상**: 두 행 모두 **1차 502(`no-deploy`) → 2차가 약 14.7초 대기 후 200**. 12-24(1차 502 → 재시도 15.3~15.8초 200)과 같은 패턴이고, 12-30(2차도 즉시 502 → 실패)과 다르다. 같은 날 11:22:38 KST 직접 호출도 14.43초 콜드 웨이크 뒤 200 OK.
- **두 실행의 시각 [추정]**: 두 행의 스텝 1 응답 `date` 가 같은 초(02:05:12 GMT = 11:05:12 KST), 스텝 2 `date` 도 같은 초(02:05:27 GMT)다. 헤더 역산으로 두 실행 모두 02:05:11~12 GMT 사이에 출발했다 → 같은 1초 안에 거의 동시에 트리거된 것으로 보인다. 정확한 트리거 타임스탬프·간격은 Studio 화면에 없어 미확인.
- 이번 확인에서 아무것도 저장하지 않았다(공개 리스팅·Docs·테스트 플로우·스케줄 수정 0).

## 2. 공개 리스팅 지표 [확정 — 11:22 KST 화면]

| 지표 | 12-30 11:25 | **12-31 11:22** | 변화 |
|---|---:|---:|---:|
| **Test 배지** | 75% | **83%** | **+8%p** |
| Latency | 562 ms | **562 ms** | 그대로 |
| Service Level | 100% | **100%** | 그대로 |
| Popularity | 8.8 | **8.8** | 그대로 |
| 평점 | 0 (0) | **0 (0)** | 그대로 |

- 플랜 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO` 그대로(수정 0) · 구독자 1(`Subscribed to BASIC`).
- **대조표 적중 — 「2행 모두 성공」 20/24 = 83.3% → 83%**: 12-17 실패 2건 창 이탈(−0/2) → 18/22, 12-31 2행 모두 성공 진입(+2/2) → 20/24 = 83.3% → 배지 83%. 「1행 성공」(19/23 = 82.6%)도 같은 83%라 배지 숫자만으로는 구분 불가 — Studio 행 수 2행으로 「2행 모두 성공」임을 확정.
- `t379-rolling14-verify.py` 재실행(12-31 2행·관측 83% 반영): **46행(성공 29·실패 17)** · 관측 18점 **18/18 적중** · 직접 창 합산 = 증분 재귀 전 지점 일치 · **exit 0**.
- 남은 실패(14일 창 12-18~12-31) 4건: 12-18 1 · 12-22 1 · 12-30 2. 다음은 01-01 에 12-18 실패 1건이 빠진다.

## 3. 판정 — 2일 연속 2행 · 12-30 전패 → T-347 지원 문의 **0원 결재 상정 권고**(발송 0)

- 12-30 2행 모두 Failed · 12-31 2일 연속 2행(둘 다 1차 502 → 재시도)으로 T-347 초안의 상정 조건(「2행·실패 반복」)에 해당한다 → **0원 결재(메일 1통) `rq-doking3-rapidapi-support` 상정 권고**. 판단 1쪽: `t391-rapidapi-support-inquiry-0won-verdict-2026-12-31.md`.
- 이번 회차에는 새 request 를 추가하지 않는다(지시: `requests 7` 유지 · `Q-01~Q-07 blocked`). `T-347` 문의 초안은 **발송 0** 유지(Drive `1vdNI0XepMftkDrYywjQJ3fjViJynT1b9`, 7,036B). 승인 전 발송·스케줄 시각 변경·플로우 수정 0.
- 스케줄·공개 리스팅·Docs·테스트 플로우 **수정 0건**. `office/decisions/doking3.jsonl` 변동 0(3행, 마지막 `d-1219-003`).
- `T-391` done 마감(작업 커밋 뒤 ack 갱신).

## 4. 증거 파일 (A-95·A-98 — 상단 계정 헤더·아바타·Provider 이름 잘라 저장)

| 파일 | 내용 | 크기·md5 |
|---|---|---|
| `rapidapi-healthcheck-results-2026-12-31.png` | Results 표 — Today at 11:05 AM 2행 모두 Successful(15,518 ms·15,304 ms) + Yesterday 2행 Failed(2,709·1,340 ms) + 지난주 Successful 행 | 394,990B · `198c207daaf85576749d2891e5be58e1` |
| `rapidapi-healthcheck-exec-report-2026-12-31-row1-headers.png` | 실행 #1 `…35877926…` — 15,518 ms · 스텝 1 809.58 ms 502 헤더(`no-deploy`)·스텝 2 14,670.12 ms 200(`uvicorn`)·Assert 통과 | 254,516B · `ffc51305e43a7860289e88907a68300e` |
| `rapidapi-healthcheck-exec-report-2026-12-31-row2-headers.png` | 실행 #2 `…f35555dc…` — 15,304 ms · 스텝 1 530.76 ms 502 헤더(`no-deploy`)·스텝 2 14,713.95 ms 200(`uvicorn`)·Assert 통과 | 254,608B · `01fdef309b43a55ae1f052c966773b0c` |
| `rapidapi-hublisting-healthcheck-success-2026-12-31.png` | Hub Listing General — Health Check Status **SUCCESS**·툴팁 `2026. 12. 31. 오전 11:05:27`·Health Check URL `/health`·Save/Discard 비활성 | 100,185B · `2933615a8fe4828e3aa1465985377522` |
| `rapidapi-public-listing-metrics-plans-2026-12-31.png` | 공개 리스팅 — `83% Test`·8.8 Popularity·100% Service Level·562ms Latency·평점 0·플랜 3줄 | 32,895B · `5be38419430e8c10e0d30fb6de0dcfda` |
| `rapidapi-schedule-single-2026-12-31.png` | Schedule — Test Schedules 1개(ON · `Every 1 day` · N. Virginia · `(none)`)·`+ Add Schedule` | 39,215B · `6f1e355fe6e676ff01b4a8f4c58ba0c6` |

## 5. 다음에 이어서 할 일

1. 01-01 11:43 48h 회차: tracker **§17** 반영 뒤 별도 실행. 01-01 예상(12-18 5행 이탈 → 16/19 에서 시작): 1행 성공 17/20 = **85%** · 2행 모두 성공 18/21 = 86% · 1성공 1실패 17/21 = 81% · 1행 실패 16/20 = 80% · 2행 모두 실패 16/21 = 76%.
2. `rq-doking3-rapidapi-support`(0원·지원 문의 1통) 상정 여부 — 이번 회차 판단서: **상정 권고**(대표님 결재 대기). 승인 전 발송 0.
3. `rq-doking3-deprecatedplan`·`rq-doking3-wfperm`·`rq-doking3-wonback-edge` 승인/권한이 오면 해당 실행.
4. 메일(10:15 KST 이후): Gmail 신규 1통(11:13 크티CTEE 광고/안내) · NAVER INBOX·Junk 신규 0(12-31 05:44 USIMSA·06:05 티빙·03:53 아이템매니아·06:23 교보문고는 10:11 회차 기록분) — RapidAPI·도킹3 심사·반려·정산·보안 변동 0 · AI-POT 합격 발표 관련 메일 0.
