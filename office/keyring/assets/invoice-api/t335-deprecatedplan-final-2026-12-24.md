# T-335③ 3호 RapidAPI `rq-doking3-deprecatedplan` 승인 시 즉시 실행 최종본 (2026-12-24)

- 작성 2026-12-24 10:47 KST · 도킹3 · 회차 `R-2026-12-24-1000` · 미승인(결정 없음) → 저장·수정 0건.
- 총괄 최종본: `office/keyring/assets/wonback/t335-approved-execution-pack-2026-12-24.md` §3~§4 (이 문서는 그 3호 부분의 현장용 사본).
- 관련: `t327-zero-cost-502-proposal-2026-12-23.md`(cron-job.org 견적) · `rapidapi-healthcheck-evidence-2026-12-23.md`.

## 1. 12-24 실측 (10:22~10:33 · 조회만)

- 공개 리스팅(10:22): 8.8 Popularity · 100% Service Level · 810ms Latency · **42% Test** · 구독자 1 · 카드 3장 `$0.00 BASIC` / `$0.00 BASIC Deprecated` / `$29.00 PRO ⭐`.
- Studio → Hub Listing → Monetize → Public Plans(10:23, `rapidapi-monetize-public-plans-2026-12-24.png`): BASIC on(100/월)·PRO on(3,000/월, Recommended)·ULTRA off·MEGA off — **`BASIC Deprecated` 는 편집 항목이 없다.** Private Plans 0.
- Community → Users → Free Users(1)(10:28): 구독자 1명 = 본인 계정(2026-12-03 구독·Active·60일 10회). Paid 0.
- RapidAPI 문서: 플랜 수정 시 기존 구독자는 옛 플랜에 남고 그 플랜이 "Deprecated Plan" 으로 표시된다 → 카드는 **구독 1명(본인)이 옛 BASIC 플랜에 남아 있어 생긴 것**.

## 2. 실행 순서 (승인 후 · 0원 · 약 10분)

1. 승인 확인: `grep -n "rq-doking3-deprecatedplan" office/decisions/*.jsonl` → 결정 행 없으면 멈춘다.
2. Free Users(1)=본인 1명·Paid 0 재확인(다르면 중단·보고).
3. 공개 리스팅 `change your plan` → 현행 `$0.00 BASIC` 으로 구독 전환(같은 $0·100/월).
4. 새로고침 → 플랜 카드 2장(`$0.00 BASIC`·`$29.00 PRO`) 확인. 남으면 RapidAPI 지원 문의 1건(승인 뒤에만).
5. Long Description 첫머리 20초 안내 저장(§3).
6. 검증: 첫 문단 표시·카드 2장·지표 변동 없음·구독 Active·`GET …/v1/formats` 200 → 캡처(아바타 가림) → md → `doking3.json` requests 에서 제거 → check → push.

## 3. 첫 문단 20초 안내 — 전/후

전 (12-24 10:22 공개 리스팅):

> **Cross-border AP invoice intake, deterministic and auditable.** Send a structured invoice and get back one normalized JSON plus a validation report:

후 (기존 두 문장 유지, 안내 1문장을 맨 앞에 추가):

> **Free-tier note:** this API runs on a free instance that sleeps after 15 minutes without traffic, so the first response can take up to about 20 seconds while it wakes up — usually 12–17 s. That is a cold start, not a test failure; the next calls answer in about 0.2 s.
>
> **Cross-border AP invoice intake, deterministic and auditable.** Send a structured invoice and get back one normalized JSON plus a validation report:

- "502 1회 재시도" 문장은 요청 범위 밖이라 넣지 않는다(README 에만 있음).
- 롤백: 추가 문장 삭제 → Save → 전 문단과 같은지 확인.

## 4. cron-job.org 5분 워밍(별건 · 0원)

- 견적: 계정 1개 + Job 1개 · `GET https://invoice-core-api.onrender.com/health` 5분마다 · KST 06:00~24:00(18h/일·216회/일) → **558h/750h 월** · 0원 · 카드 없음.
- 순서: 가입(이메일 인증) → Job 등록(Every 5 minutes·KST 06–24시·timeout 30s) → Test run 200 → 24h 모니터링(첫 요청 200·0.2초대, 11:05 scheduled, Render 사용량) → `wfperm` 승인 시 하나만 남김.
- 승인 전 실행 0건.
