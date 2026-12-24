# T-339② RapidAPI Studio 스케줄 상태 1회 확인 — Test Schedules 1개(Every 1 day·ON) · 중복 트리거는 12-25 11:05 재확인 예고 (변경 0)

`T-339`②: 12-24 11:05 scheduled Health check 가 **2행** 기록됐던 3호 Invoice Core API(Studio → Invoice Core API → Tests → API Healthcheck)의 **Schedule 설정 화면을 1회 확인**했다. 설정 변경은 0건이다(12-24 12:26~12:28 KST, 조회만).

- 결론: **등록된 스케줄은 1개뿐** — `Every 1 day`(수정 화면 표기 `Every 24 hours`) · 토글 ON · N. Virginia · Environment `(none)`. 두 번째 실행 행은 우리 스케줄 설정이 아니라 RapidAPI 플랫폼 쪽 중복 트리거로 보인다(12-22 같은 현상, T-335⑤ 기록).
- 캡처 3장은 상단 계정 아바타(좌 상단 "Personal Account" 원형·우 상단 프로필 원형)를 검게 가린 사본이다(A-94·A-95·A-98). 화면에 실명·이메일·API 키 없음.
- **변경 0**: 아무 필드도 저장하지 않았다. 아침 11:24 확인(T-335⑤)과 같은 상태다.

## 1. Schedule 화면 (12-24 12:27 KST)

![RapidAPI schedule T-339](rapidapi-t339-schedule-single-every1day-2026-12-24.png)

- 경로: `rapidapi.com/studio → Invoice Core API → Tests → API Healthcheck → Schedule`
- **Test Schedules: 1개**
  - 토글: **ON** (파란색)
  - 주기: **Every 1 day**
  - 위치: N. Virginia · 환경: (none)
  - 오른쪽 편집(연필)·삭제(휴지통) 버튼
- Add Schedule: `+ Add Schedule` 버튼 아래 추가 항목 없음 → 스케줄 1개뿐

### 수정(연필) 화면 확인 — 저장하지 않고 Cancel (12:27:26 KST)

![RapidAPI schedule edit T-339](rapidapi-t339-schedule-edit-every24h-2026-12-24.png)

- Schedule Frequency: **Every 24 hours**
- Environment: None (default)
- Locations: **1 location selected**
- `Submit`/`Cancel` 중 **Cancel** 클릭 → §1 상태(Every 1 day·ON) 그대로. 저장 0건.

## 2. Results 화면 — 12-24 11:05 scheduled 2행, 12-23·12-21·12-20·12-19 는 1행 (12:27:38 KST 조회)

![RapidAPI results T-339](rapidapi-t339-results-two-rows-2026-12-24.png)

| Created | Trigger | 결과 | Execution Time | 비고 |
|---|---|---|---:|---|
| Today at 11:05 AM | scheduled | Successful | 16167 ms | 12-24 #1 |
| Today at 11:05 AM | scheduled | Successful | 16409 ms | 12-24 #2 — 같은 분 중복 |
| Yesterday at 11:05 AM | scheduled | Successful | 16841 ms | 12-23 1행 |
| Last Tuesday at 12:11 PM | manual | Successful | 24049 ms | 12-22 12:11 수동 재검증 |
| Last Tuesday at 11:05 AM | scheduled | Successful | 15277 ms | 12-22 #1 |
| Last Tuesday at 11:05 AM | scheduled | Failed | 716 ms | 12-22 #2 — 502 |
| Last Monday at 11:05 AM | scheduled | Successful | 14294 ms | 12-21 1행 |
| Last Sunday at 11:05 AM | scheduled | Successful | 13208 ms | 12-20 1행 |
| Last Saturday at 11:05 AM | scheduled | Successful | 13510 ms | 12-19 1행 |
| Last Friday at 12:35 PM | manual | Successful | 17511 ms | 12-18 수동 |

## 3. 다음 실행 시각과 확인 예고

- 스케줄은 **하루 1회 11:05 KST**(N. Virginia 기준 매일 같은 시각)로 등록돼 있고, 최근 실행 기록은 12-19·12-20·12-21·12-23 이 모두 "11:05 AM" 1행이다. 따라서 **다음 예정 실행은 12-25 11:05 KST** 다(화면에 별도 "next run" 표기는 없어, 직전 실행 이력의 고정 시각으로 판단).
- **12-25 11:05 확인 예고**: 다음 회차(12-25 12:00 검수 전)에 Results 화면을 다시 열어 **12-25 11:05 scheduled 행이 1행인지 2행인지** 확인한다. 1행이면 플랫폼 중복 트리거가 간헐적(12-22·12-24 만 2행)임이 확인되고, 2행이면 반복 패턴으로 기록한다. **설정 변경은 계속 0건** 유지(스케줄 1개·Every 1 day 그대로).
- 이번 확인은 조회만 했고 아무것도 저장하지 않았다(브라우저 세션은 작업 후 닫음).

## 4. 부가 관찰 (변경 대상 아님, 참고)

- Tests 목록 페이지(12:26): 테스트는 `API Healthcheck` 1건, Status `success`, Last Executed `an hour ago`, Schedule `Every 1440 minutes`.
- 테스트 상세를 여는 순간 상단에 `Error fetching app keys for context "12502608"` 경고 배너가 한 번 떴으나(12:26), Schedule·Results 화면은 정상 로드됐고 실행 기록도 그대로다 — 조회 중 지나가는 경고로 보고, 변경·조치 없음.
