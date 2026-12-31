# T-391② RapidAPI 중복 트리거 지원 문의 — 0원 결재 상정 판단 (2026-12-31)

- 작성: 2026-12-31 11:30 KST · 도킹3 · 회차 `R-2026-12-31-1000` · 인박스 `T-391`② (11:15 예약 실행)
- 질문: 12-30 에 이어 12-31 에도 2행 중복이 반복됐다. 보관 중인 `T-347` RapidAPI support 문의 초안(Drive `1vdNI0XepMftkDrYywjQJ3fjViJynT1b9`, 7,036B, **발송 0**)을 **0원 결재(메일 1통)**로 상정할 것인가?
- **판단: 상정 권고.** `rq-doking3-rapidapi-support`(0원 · 지원 문의 제출 1회) 한 건으로 올린다. 단 이번 회차에는 새 request 를 추가하지 않는다(지시: `requests 7` 유지 · `Q-01~Q-07 blocked` · 발송 0 · 공개 수정 0). 이 문서가 결재 1쪽이며, 도킹1·대표님이 결재 목록에 올려 승인하면 1회 제출한다.

## 0. 한 장 요약

| 항목 | 내용 |
|---|---|
| 무엇 | RapidAPI 지원에 보내는 영문 문의 **메일 1통** — 「스케줄은 1개(`Every 1 day`)뿐인데 scheduled 「API Healthcheck」 가 같은 11:05분에 2행으로 중복 실행된다」 |
| 비용 | **0원** (RapidAPI Basic 무료 / 초안 완성 7,036B, 영문 그대로 붙여넣기용) |
| 바뀌는 것 | **없음** — 스케줄·테스트 플로우·공개 리스팅 수정 0. 생기는 것: RapidAPI 지원 티켓 1건(계정 접점 1회) |
| 나가는 정보 | 실행 ID 2개(예: `testexecution_…`)·공개 endpoint URL(`invoice-core-api.onrender.com/health`)뿐. 실명·계정 이메일·계정 ID·API ID 는 `[YOUR NAME]` 등 플레이스홀더(승인 뒤 발송 시에만 채움, 저장소에 남기지 않음) |
| 왜 지금 | 12-30 **2행 모두 실패**(공개 Test 78%→75%, Health Check FAILURE) · 12-31 **2일 연속 2행**(두 행 모두 1차 502 → 약 14.7초 뒤 200) · 최근 10일 중 2행 5일 |
| 결론 | 문의 비용(0원·1통) ≪ 답이 없을 때의 반복 위험 → **상정 권고** |

## 1. 근거 (12-31 11:17~11:25 KST Studio 실측 · `rapidapi-healthcheck-evidence-2026-12-31.md`)

1. **반복 빈도**: 12-22·24·25·30·31 **2행** / 12-23·26·27·28·29 1행 — 최근 10일 중 2행 5일, **최근 2일 연속 2행**. 어느 확인에서도 스케줄은 `Every 1 day` **1개**뿐(12-24·12-30·12-31 확인).
2. **실제 피해 관측**: 12-30 두 행 모두 Failed → 공개 Test 78%→75%(−3%p) · Health Check Status FAILURE. 12-31 은 두 행 모두 1차 502(`x-render-routing: no-deploy`) 뒤 2차에서 14.67·14.71초 대기 후 200 — 중복이 없었다면 1번의 502 재시도로 끝났을 실행이 **2배(4회 `Http.get`)** 일어났다.
3. **답이 없는 질문 3개**(초안 §1 Questions): ① 알려진 플랫폼 이슈인지, 우리 쪽에서 바꿀 것이 있는지 ② 두 실행이 모두 Basic 플랜 실행 한도에 잡히는지 ③ 공개 `Test` 점수에 두 실행이 모두 반영되고 중복 실패도 각각 실패로 세는지 — 모두 공개 문서에서 확인되지 않았다.
4. **상관 실패**: 같은 시각 같은 콜드 상태에서 두 행이 함께 출발하므로, 12-30 처럼 **2행 모두 실패**하면 하락이 2배이고 Health Check 는 다음 성공까지 FAILURE 로 남는다. 반대로 정상일 땐 오늘처럼 1차 502 가 두 번 겹친다.
5. **비용·범위**: 0원 · 메일 1통 · 승인 뒤 1회 제출. 스케줄 시각 변경·플로우 수정은 제안하지 않는다(12-28 `t367` 판정대로 주기 증설·변경은 효과 없음).

## 2. 대안 비교

| 안 | 내용 | 장점 | 단점·위험 | 판정 |
|---|---|---|---|---|
| **A 상정** | `rq-doking3-rapidapi-support` 0원 결재 → 승인 시 support.rapidapi.com *Submit a request* 1회 제출 | 0원·1통·수정 0 · 쿼터/Test 산정·플랫폼 이슈 여부를 공식 답으로 확정 | 계정 접점 1회 생김 · 답변 대기 | **권고** |
| B 보관 유지 | 초안 Drive 보관만, 아무것도 안 함 | 접점 0 · 결재 7건 그대로 | 2일 연속 2행이 계속되면 12-30 같은 전패·Test 하락 반복, 궁금증 그대로 | 비권장 (상정 조건 충족) |
| C 스케줄·플로우 변경 | 스케줄 시각 변경·재시도 추가 등 | — | 승인 필요 · 11:05 고정 깨짐 · 효과 미입증(t367) | 제외 (승인 전 0) |

## 3. 상정 문구 (준비 — 아직 requests[] 에 추가하지 않음)

- id: `rq-doking3-rapidapi-support` (기존 `rq-doking3-` 접두사와 겹치지 않음)
- 제목: `RapidAPI 지원 문의 제출 1회 — scheduled Health check 중복 트리거(최근 10일 중 5일 2행)`
- ask: `0원. T-347 영문 초안(Drive 1vdNI0XepMftkDrYywjQJ3fjViJynT1b9 · 7,036B · 발송 0)을 support.rapidapi.com Submit a request 로 1회 제출합니다. 스케줄·플로우·공개 리스팅 수정 0. 플레이스홀더 [YOUR NAME]·[ACCOUNT EMAIL]·[ACCOUNT ID]·[API ID] 4곳만 채워 보냅니다.`
- 근거: `rapidapi-healthcheck-evidence-2026-12-31.md` §1·§3 · `rapidapi-test-recovery-tracker-2026-12-19.md` §17 · `t347-rapidapi-dup-trigger-inquiry-draft-2026-12-25.md`

## 4. 승인 시 실행 절차 (지금은 0)

1. support.rapidapi.com → *Submit a request* → Technical → 초안 §1 Subject·Body 붙여넣기 → 플레이스홀더 4곳만 채움 → 제출 1회.
2. 받은 티켓 번호·응답을 이 폴더에 `t347-rapidapi-inquiry-receipt-…md` 로 기록.
3. 승인 전에는 **발송 0 · 스케줄·플로우 수정 0** 유지.
