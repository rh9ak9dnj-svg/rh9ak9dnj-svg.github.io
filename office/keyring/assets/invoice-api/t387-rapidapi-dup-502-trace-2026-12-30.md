# T-387 ②③ — RapidAPI `12-30 11:05` scheduled 2행 중복·`502 no-deploy` 원인 추적(읽기 전용) + `12-31 11:05` 배지 검증 체크리스트

- 작성: 2026-12-30 12:15~12:30 KST · 도킹3 · 회차 `R-2026-12-30-1600` · 인박스 `T-387` ②③
- 방법: 원격 브라우저(Chrome, exit KR, 기존 로그인 세션)로 RapidAPI Studio → Invoice Core API → Tests → API Healthcheck → **Schedule**(+ 편집 화면 → Cancel) → **Results** → Execution Report #1·#2 → **Analytics**(Summary) 읽기만 했다(12:16~12:22 KST). 저장·수정·수동 실행·삭제 **0**.
- 캡처는 상단 계정 헤더·아바타를 잘라낸 사본(A-95·A-98). 화면에 실명·이메일·API 키 없음.
- 이어지는 문서: `rapidapi-test-recovery-tracker-2026-12-19.md` **§16**, `rapidapi-healthcheck-evidence-2026-12-30.md`(11:15 회차 §15 기록).

## 1. 확정 — Studio 화면에서 직접 읽은 것

### 1-1. Schedule — 스케줄은 **1개뿐**, 다음 실행 시각·생성/수정 이력은 화면에 없다 [확정]

| 항목 | 화면 실측 (12-16 KST) |
|---|---|
| Test Schedules | **1개** — 토글 **ON** · `Every 1 day` · `N. Virginia` · 환경 `(none)` · 오른쪽 연필(편집)·휴지통(삭제) 버튼 |
| `+ Add Schedule` | 버튼 아래 추가된 항목 없음 → 스케줄 1개뿐 |
| 편집(연필) 화면 | `Schedule Frequency` **Every 24 hours** · `Environment` None (default) · `Locations` **1 location selected** · `Submit`/`Cancel` → **Cancel 클릭(저장 0)** → 목록은 `Every 1 day`·ON 그대로 |
| Tests 목록(12:16) | `API Healthcheck` 1건 · Schedule `Every 1440 minutes` |
| **다음 실행 시각** | 화면에 별도 "next run" 표기 **없음** (직전 실행 이력의 11:05 고정 시각으로만 판단) |
| **생성/수정 이력** | 화면에 **없음** (만든 시각·수정 시각·변경자 표시 없음) → **미확인** |

![T-387 schedule single every 1 day](t387-rapidapi-schedule-single-every1day-2026-12-30.png)

![T-387 schedule edit every 24 hours](t387-rapidapi-schedule-edit-every24h-2026-12-30.png)

### 1-2. `12-30 11:05` scheduled 2행 — Execution Report 두 건 [확정]

Results 표 첫 두 행이 모두 `Today at 11:05 AM · scheduled · complete · (none) · N. Virginia · Failed`(2,709 ms · 1,340 ms). 각 `View Report` → `Show Details` → `Response Headers`를 읽어 대조했다.

| 항목 | 실행 #1 (표 첫 행) | 실행 #2 (표 둘째 행) |
|---|---|---|
| 실행 ID | `testexecution_6f595db8-305e-4507-a09f-0edb6e5984ae` | `testexecution_423a0b05-a993-41dc-9e35-f5b26d40a878` |
| Created 표기 | Today at 11:05 AM | Today at 11:05 AM |
| 결과 · 시간 | **Failed · 2,709 ms** (Timeout 300,000 ms) | **Failed · 1,340 ms** (Timeout 300,000 ms) |
| 스텝 1 `Http.get` | **1,987.01 ms — 502 Bad Gateway** | **757.05 ms — 502 Bad Gateway** |
| 스텝 1 `date` | `Wed, 30 Dec 2026 02:05:11 GMT` | `Wed, 30 Dec 2026 02:05:09 GMT` |
| 스텝 1 `rndr-id` | `15393150-38d0-4b21` | `4d951572-92e3-4978` |
| 스텝 1 `cf-ray` | `a71d7a5e0b1db262-IAD` | `a71d7a57e9342ade-IAD` |
| 스텝 1 `x-render-routing` | **`no-deploy`** | **`no-deploy`** |
| 스텝 2 `Http.get` | **719.16 ms — 502 Bad Gateway** | **579.54 ms — 502 Bad Gateway** |
| 스텝 2 `date` | `Wed, 30 Dec 2026 02:05:12 GMT` | `Wed, 30 Dec 2026 02:05:10 GMT` |
| 스텝 2 `rndr-id` | `f5f3fed5-70f4-4b1d` | `1ed7a964-c15a-407c` |
| 스텝 2 `cf-ray` | `a71d7a6aa812b262-IAD` | `a71d7a5ca8b82ade-IAD` |
| 스텝 2 `x-render-routing` | **`no-deploy`** | **`no-deploy`** |
| 스텝 3 `Assert.equals` | 0.02 ms 실패 — `apiResponse2.status` is "502" (number), expected "200" (string) | 0.01 ms — 같은 실패 |
| 응답 공통 헤더 | `content-type: text/html; charset=utf-8` · `transfer-encoding: chunked` · `connection: keep-alive` · `cf-cache-status: DYNAMIC` · `server: cloudflare` · `alt-svc: h3=":443"; ma=86400` | 〃 |
| 응답 본문 | Render 502 HTML — `Bad Gateway` · `This service is currently unavailable. Please try again in a few minutes.` · `Request ID: a71d7a5e0b1db262-IAD` | 같은 502 HTML · `Request ID: a71d7a5ca8b82ade-SIN` (cf-ray hex `a71d7a5ca8b82ade`와 같고 접미사만 헤더 `-IAD` 대신 본문 `-SIN`) |

- 4번의 `Http.get`(두 실행 × 1·2차) 모두 **502 + `x-render-routing: no-deploy`**. 스텝 2는 1차 실패 뒤 대기 없이 이어서 나간 재시도 호출이고, 그것도 즉시 502를 받았다.
- 스텝 1·2의 `date`는 `rndr-id`·`cf-ray`와 함께 요청마다 새로 붙는다(4개 모두 다른 값) → 재시도도 실제로 Render 라우터까지 도달했고, 라우터가 `no-deploy`로 502를 돌려줬다.

![T-387 exec report row1 headers](t387-rapidapi-exec-report-2026-12-30-row1-headers.png)

![T-387 exec report row2 headers](t387-rapidapi-exec-report-2026-12-30-row2-headers.png)

### 1-3. Analytics(Summary) — 44행 = 성공 27 · 실패 17 [확정]

Tests → API Healthcheck → Analytics (From 2026-11-30 To 2026-12-30): **SUCCESSFUL TEST RUNS 27 · FAILED TEST RUNS 17 · TOTAL TEST RUNS 44** — `t379-rolling14-verify.py`의 44행 로그(성공 27·실패 17)와 일치한다.

![T-387 analytics summary](t387-rapidapi-analytics-summary-2026-12-30.png)

## 2. 2행의 트리거 시각 — 화면은 분 단위뿐, 헤더로 역산한 범위 [추정]

- Studio는 `Created`를 **분 단위(11:05 AM)** 로만 보여 주고, 초·밀리초가 찍힌 트리거 타임스탬프 필드(또는 정렬 가능한 시각 값)는 화면에 없다. 실행 Report의 Permalink(`…/results/report?testExecution=testexecution_…`)도 실행 ID만 담고 열면 `Cannot GET` 오류였다(시각 단서 없음). → **정확한 트리거 타임스탬프(초/밀리초)는 미확인**.
- 대신 `date`(응답이 만들어진 초, GMT)에서 스텝 소요시간을 빼서 **첫 요청 시작 시각의 범위**를 역산했다(date가 응답 생성 시점이라는 가정 → ±1초 창).

| 실행 | 첫 요청 `date` | 스텝 1 시간 | 역산한 첫 요청 시작 (GMT / KST) |
|---|---|---|---:|
| #2 (`423a0b05…`) | 02:05:09 GMT | 757.05 ms | **~02:05:08.24–02:05:09.24 GMT** / 11:05:08.24–11:05:09.24 KST |
| #1 (`6f595db8…`) | 02:05:11 GMT | 1,987.01 ms | **~02:05:09.01–02:05:10.01 GMT** / 11:05:09.01–11:05:10.01 KST |

- 두 실행의 시작 간격은 **대략 0.2~1.7초**(범위가 겹쳐 정확값은 모름). 같은 시스템 시각 11:05대에 두 번 평가됐다는 것까지는 확정이다.
- 실행 안의 흐름: #2 요청1(02:05:09대) 757.05 ms 502 → 곧바로 요청2(02:05:10대) 579.54 ms 502 → Assert 실패. #1 요청1(02:05:11대) 1,987.01 ms 502 → 요청2(02:05:12대) 719.16 ms 502 → Assert 실패.
- **표의 행 순서와 실제 시간 순서가 반대다[추정]**: 표는 #1(2,709 ms)이 위, #2(1,340 ms)가 아래인데, 헤더로 역산하면 #2가 먼저 시작해 먼저 끝났다(#2 종료 ≈ 02:05:10.6, #1 종료 ≈ 02:05:11.7). 표는 실행 시각이 아니라 다른 기준(예: 완료 역순)으로 정렬된 것으로 보인다 — 정렬 규칙은 화면에 없다.

## 3. `12-22`·`12-24`·`12-25` 2행 발생일과 `12-30` 비교 [확정 — 각 날짜 evidence 문서]

| 날짜 | 행 수 | 결과 | 1차 `Http.get` | 2차 `Http.get` | 응답 `date`(1차) | 502 비고 |
|---|---:|---|---|---|---|---|
| 12-22 | 2 | #1 **Success** 15,277 ms · #2 **Failed** 716 ms | #2: 714.35 ms 502 `no-deploy` | (재시도 스텝 없음) | 02:05:00 GMT (실패 행) | **2행 중 1행만 502** — 그때 플로우는 1회 `Http.get` + Assert |
| 12-24 | 2 | **둘 다 Success** 16,167 ms · 16,409 ms | #1: 844.31 ms **502** → #2: 622.91 ms **502** | #1: 15,320.54 ms **200** · #2: 15,783.89 ms **200** | 02:05:04 GMT (#1) | **1차 502 → 재시도 200** (재시도가 회복) |
| 12-25 | 2 | **둘 다 Success** 14,850 ms · 14,596 ms | #1: 14,538.69 ms **200** · #2: 14,346.38 ms **200** | #1: 311.35 ms 200 · #2: 248.76 ms 200 | 02:05:19 GMT (#2) | **502 없음** (1차가 바로 200) |
| **12-30** | 2 | **둘 다 Failed** 2,709 ms · 1,340 ms | #1: 1,987.01 ms **502** · #2: 757.05 ms **502** | #1: 719.16 ms **502** · #2: 579.54 ms **502** | 02:05:09 GMT (#2) · 02:05:11 GMT (#1) | **4번 모두 502 — 2행 모두 실패는 처음** |

**공통점**
1. **날짜**: 12-22·24·25·30 — 모두 11:05 scheduled, **같은 11:05분에 두 행**. 스케줄은 그때마다 1개(`Every 1 day`)로 확인됐다 → 두 번째 행은 우리 스케줄 설정에서 나올 수 없다(플랫폼 쪽 중복 트리거).
2. **패턴**: 최근 9일 중 2행일은 12-22·24·25·30 **4일**, 1행일은 12-23·26·27·28·29 **5일** — 간헐적이지만 반복된다(4일 연속 1행 뒤 재발).
3. 두 행 모두 `Trigger: scheduled` · `Location: N. Virginia` · `Environment: (none)` · `Status: complete` 로 같다.
4. 502가 난 요청은 모두 `x-render-routing: no-deploy` · `content-type: text/html` · `server: cloudflare` · `cf-ray …-IAD`의 Render 502 HTML 이다(12-22·24 1차와 12-30 4회).

**차이점**
1. **12-30이 처음으로 「2행 모두 실패」다.** 12-22는 2행 중 1행만 실패(성공 1건은 15.3초 콜드 기동 후 200), 12-24는 두 행 다 1차 502 뒤 재시도가 15.3~15.8초 대기해 200을 받아 성공했다. 12-30은 재시도(2차)가 **0.58~0.72초 만에 또 502** — 기동 대기 없이 라우터가 `no-deploy`를 다시 돌려줬다[추정].
2. 같은 11:05라도 502 응답의 `date`는 12-22 02:05:00 → 12-24 02:05:04 → 12-30 02:05:09~12로 조금씩 다르다(스케줄이 걸린 분 안에서 초 단위로는 매번 달라진다는 뜻 — 트리거 시각의 초 값은 조정이 없고 실행마다 흔들린다)[추정].
3. 12-30은 1차 502까지 0.76~1.99초가 걸려(12-24의 0.62~0.84초, 12-22의 0.71초보다 길다). 잠든 인스턴스를 깨우려는 라우팅이 조금 더 오래 시도된 뒤 실패한 것으로 보인다[추정].

## 4. 추정과 미확인 — 구분

**확정 (Studio 화면·헤더에서 직접 읽음)**
- 스케줄은 **1개**뿐: `Every 1 day`(편집 화면 `Every 24 hours`) · 토글 ON · `N. Virginia` · 환경 `(none)` · 위치 1곳. 변경 **0**(연필 → Cancel).
- `12-30 11:05` scheduled 행은 **2개**, 둘 다 **Failed** · **2,709 ms / 1,340 ms** · 실행 ID `6f595db8…` / `423a0b05…`, 스텝 시간·`date`·`rndr-id`·`cf-ray`는 §1-2 표 그대로.
- 4번의 `Http.get` 모두 **502**, 모두 **`x-render-routing: no-deploy`**, 4개 응답의 `rndr-id`·`cf-ray`·`date`가 서로 다르다(각각 별개의 실제 요청).
- Analytics 총계 44행 = 성공 27 · 실패 17.
- 스케줄 화면에 **다음 실행 시각 표기 없음**, **생성/수정 이력 없음**.

**추정**
- 두 번째 행은 **RapidAPI 플랫폼 쪽 중복 트리거**다(스케줄이 1개이므로 우리 설정만으로는 설명되지 않는다).
- 502는 **Render 무료 인스턴스가 잠든 사이의 콜드 기동 실패** — 1차는 `no-deploy` 라우팅, 2차도 기동이 시작되기 전 같은 상태를 받은 것으로 본다. 12-30 11:25:45 직접 GET `/health`는 15.59초 뒤 200을 받았으므로(11:15 회차 §15) 서비스·배포 자체는 정상.
- 두 실행 중 **#2가 먼저 시작·종료**했고, 표 행 순서는 시간 순이 아니다.
- 502 응답의 초 값이 매번 다른 것은 스케줄러의 초 단위 지터로 보인다.

**미확인 (Studio만으로 확정 불가)**
- 정확한 트리거 타임스탬프(초/밀리초) — 화면에 필드가 없다(§2의 범위는 헤더 역산).
- 두 실행의 정확한 시작 간격·정렬 규칙.
- 플랫폼 내부의 중복 트리거 원인(큐 중복 발행·재시도 로직 등), 스케줄 생성/수정 이력, 다음 실행 예약 시각.
- 2차(재시도)가 왜 15초를 기다리지 않고 즉시 502를 받았는지 — 라우터가 인스턴스 기동을 기다리는 기준(12-24는 15초 대기 후 200)이 이날은 왜 적용되지 않았는지.
- 12-24 #2의 1차 `date`(기존 evidence에 미기재 — 화면 재확인 필요 시 추후).

## 5. 판정·조치 (읽기 전용 유지)

- 이번 회차 **수정 0**: Schedule·테스트 플로우·Hub Listing·Monetize·공개 리스팅 어디에도 저장하지 않았다(연필 → Cancel, Hub Listing Save/Discard 비활성 그대로).
- 12-30 2행 재발 + 처음으로 「2행 모두 실패」 → tracker `§11`의 「해소」 판정 철회(§15) 유지. `T-347` 문의 초안(Drive `1vdNI0XepMftkDrYywjQJ3fjViJynT1b9`) **발송 0 보관** · `rq-doking3-rapidapi-support` 상정 0 · 결재 7건 그대로.
- 스케줄·플로우 변경은 승인 사항이 아니다(설정 변경 0 유지). 공개 요금표·문구 변경은 `rq-doking3-deprecatedplan` 미승인 유지.

## 6. 증거 파일 (A-95·A-98 — 상단 계정 헤더·아바타·Provider 이름 잘라 저장)

| 파일 | 내용 | 크기·md5 |
|---|---|---|
| `t387-rapidapi-schedule-single-every1day-2026-12-30.png` | Schedule — Test Schedules 1개(ON · `Every 1 day` · N. Virginia · (none)) · Add Schedule | 87,596B · `4691972ea7d953679c5de45edcb08512` |
| `t387-rapidapi-schedule-edit-every24h-2026-12-30.png` | Schedule 편집(저장 전) — Every 24 hours · Environment None (default) · Locations 1 location selected · Submit/Cancel | 117,731B · `2d10c0ce0bd65052f09cd5043e427ba8` |
| `t387-rapidapi-exec-report-2026-12-30-row1-headers.png` | 실행 #1 `6f595db8…` — 2,709 ms · 스텝 1(1,987.01 ms · 502 · date 02:05:11 · `no-deploy`)·스텝 2(719.16 ms · 502 · 02:05:12) 헤더 | 272,184B · `a8a088c71f97ee2dd364ebf6dc3459ea` |
| `t387-rapidapi-exec-report-2026-12-30-row2-headers.png` | 실행 #2 `423a0b05…` — 1,340 ms · 스텝 1(757.05 ms · 502 · 02:05:09 · `no-deploy`)·스텝 2(579.54 ms · 502 · 02:05:10) 헤더 | 291,785B · `1b9680ed706902e777bf746dec677810` |
| `t387-rapidapi-analytics-summary-2026-12-30.png` | Analytics Summary 11-30~12-30 — Successful 27 · Failed 17 · Total 44 | 113,617B · `f6087458bcf722ffff546d55667276b9` |

---
---

# ③ `12-31 11:05` 배지 검증 체크리스트 (다음 회차 대조표)

- 기점: 12-30 11:25 실측 **18/24 = 75%** (tracker §15-2). 12-31 11:05가 14일 창의 첫날(12-17) 중 실패 2건을 떠나보낸다 → **창 시작 상태 18/22**, 여기에 12-31 당일 실행이 들어온다.
- 규칙: `Test(t) = round_half_up(성공/전체 × 100)` · 14일 창 `[t-13..t]` (tracker §2·§15-3, `t379-rolling14-verify.py`, 12-30 재실행 exit 0 · 관측 17/17 적중).
- 메인 에이전트가 `2026-12-31 11:15` 일회성 예약을 별도 등록한다. 이 절은 그 회차가 그대로 대조할 표만 둔다.

## ③-1. 결과별 대조표 (§15-5)

| 12-31 11:05 결과 | 분자/분모 | **예상 Test 배지** | 실측 배지 | 일치? |
|---|---:|---:|---:|---|
| **1행 성공 (기본 가정)** | 19/23 | **83%** (82.6) | | |
| 2행 모두 성공 | 20/24 | **83%** (83.3) | | |
| 2행 중 1성공 1실패 | 19/24 | **79%** (79.2) | | |
| 1행 실패 | 18/23 | **78%** (78.3) | | |
| 2행 모두 실패 | 18/24 | **75%** (75.0) | | |

- 83%는 「1행 성공」과 「2행 모두 성공」이 같은 값으로 반올림된다 → **배지 숫자만으로는 구분 불가, Studio 행 수로 판정**한다.
- 표에 없는 행 수(3행 이상)가 나오면 §15-3 스크립트에 그 날 행을 넣어 다시 계산한다(모델 밖 → 별도 기록).
- 불일치가 나오면: ① 행 수·결과를 다시 읽고 ② `t379-rolling14-verify.py` LOG에 12-31 행을 추가해 45행으로 재실행(관측 17점 적중·두 방법 일치 확인) ③ 궤적표 01-01 기점을 실측으로 다시 계산한다.

## ③-2. 체크리스트 (12-31 11:15 회차)

- [ ] **1. Studio Results** — RapidAPI Studio → Invoice Core API → Tests → API Healthcheck → Results 상단. `Today at 11:05 AM` 행 **수(1/2/…)** · 각 결과(`Successful`/`Failed`) · Execution Time · Trigger `scheduled` · Location `N. Virginia` · Status `complete`. (읽기 전용)
- [ ] **2. 2행 이상이면 각 View Report** — 실행 ID(`testexecution_…`) · 스텝 1·2 시간 · `date`(GMT) · `rndr-id` · `cf-ray` · `x-render-routing`(있으면 `no-deploy`).
- [ ] **3. 대조** — ③-1 표에서 분자/분모·예상 배지 확정. (예: 1행 성공 → 19/23 → 83%)
- [ ] **4. 공개 Test 배지** — 공개 리스팅 또는 Studio Hub Listing 지표에서 실측: **Test %** · Latency · Service Level · Popularity · 평점. ③-1 「일치?」에 Y/N. (첫 로드 `N/A Test` → 새로고침 후 값: 12-25 관찰)
- [ ] **5. Hub Listing → General** — Health Check Status(`SUCCESS`/`FAILURE`) · 툴팁 마지막 실행 시각(`11:05:xx`) · Save/Discard 비활성 확인(변경 0).
- [ ] **6. 불일치 시** — §15-3 스크립트 갱신·재실행(45행, `exit 0` 확인) → 01-01 ~ 01-13 궤적표 재계산. (12-31 실패가 창에 남으면 100% 도달일이 다시 뒤로 밀린다)
- [ ] **7. 기록** — tracker **§17**(12-31 실측) + 캡처(상단 아바타·Provider 이름 가림, A-95·A-98) + 48h 회차(01-01 11:43)로 인계.
- [ ] **8. 메일 변동** — RapidAPI 심사·반려·정산·보안 변동 1줄(A-99·A-100).
- [ ] **9. 판정** — 수정 0 유지, `T-347` 초안 발송 0 · `rq-doking3-rapidapi-support` 상정 0, 결재 7건 blocked 그대로(변동 없을 때).

## ③-3. 참고 — 01-01 이후 기대값 [추정, 매일 1행 성공 가정]

12-31 1행 성공(19/23 83%) → 01-01: 12-18 이탈(성공 4·실패 1) + 당일 성공 1 → 16/19 **84%** → 01-05 88% → 01-13 **100%**. (tracker §15-4 궤적표·`t379-rolling14-verify.py` 출력 그대로)
