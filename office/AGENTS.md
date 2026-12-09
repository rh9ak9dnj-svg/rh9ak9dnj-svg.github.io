# 10명 기록 규칙 (12-09 신규 구조)

도킹1~4 · 키링1~4 · 브이1~2가 함께 쓰는 사무실 기록 방식입니다. **규칙은 이 파일 하나만 보면 됩니다.**
(옛 방식 설명은 `office/README.md` 에 그대로 남아 있지만, 12-09 부로 `data.json`·`keyring-data.json` 은 **동결(읽기 전용)** 입니다.)

## 0. 한 줄 원칙

> **내 파일 하나만 쓴다. 상태는 저장하지 말고, 읽을 때 합쳐진다. 남의 일은 고치지 말고 요청으로 남긴다.**

12-08에 키링2가 `keyring-data.json` 을 4번 전면 교체해 키링3 완료기록 2건이 사라졌고, 12-05 이후 그 파일은 108커밋 중 24번이 1,000줄 넘는 전면 교체였습니다. 원인은 규칙을 몰라서가 아니라 **"한 파일 안의 내 칸"** 이라는 구조였습니다. 그래서 파일을 나눴습니다.

## 1. 파일 지도 — 쓰는 사람이 하나뿐인 파일들

| 파일 | 쓰는 사람 | 읽는 사람 |
| --- | --- | --- |
| `office/agents/{내 id}.json` | **나만** | 전원 |
| `office/registry/{내 id}.json` | **나만** (내가 맡은 서비스 상태) | 전원 |
| `office/decisions/{내 id}.jsonl` | 도킹1 (내 요청에 대한 대표님 결정) | 전원 |
| `office/inbox/{내 id}.json` | 도킹1 | 나 |
| `office/round.json` | 도킹1 | 전원 |
| `office/summary.json` | 도킹1 | 전원 |
| `office/board/{deadlines,revenue,review}*.json` | 도킹1 | 전원 |
| `office/report/R-*.json` | 도킹1 | 전원 |
| `office/archive/2026-12.json` | 도킹1 | (화면은 안 읽음) |
| `office/data.json` · `office/keyring-data.json` | **없음(동결)** | 옛 화면(3일) |

- 내 id: `doking1`~`doking4`, `keyring1`~`keyring4`, `vooy1`~`vooy2`.
- 남의 파일·보드·요약·회차는 **읽기만** 합니다. 고치면 그 회차는 미이행으로 기록됩니다.

## 2. 회차 — 하루 두 번, 시작할 때 이 한 줄

```bash
python3 office/round_sync.py --id {내 id} --auth ok --beat
```

이것 하나로 ① 이번 회차 ② 내 지시와 마감 ③ 계정 상태 ④ 메일 요약 ⑤ 내 카드가 한 화면에 나오고, **확인 기록이 `office/.state/` 에 남습니다.** 이 기록이 없으면 내 커밋·푸시가 **거절**됩니다(12-09 보완 1번 — "지시를 못 받았다"와 "안 했다"를 구분하기 위해).

| 시각 | 나 | 도킹1 |
| --- | --- | --- |
| 08:00 | — | `round.json`·`inbox` 발행 |
| 10:00 · 16:00 | `round_sync.py` → 작업 → 종료 기록 | — |
| 12:00 · 18:30 | — | `round_report.py` 로 10명 시작/완료/미이행 집계, `decide.py` 로 결정 기록 |
| 수시 | 결과를 내 파일·Drive에 | 결재 대기 카드 보고 |

- 토큰이 401이면 **아무것도 쓰지 말고** `beat.auth` 에 `"401"` 만 남기고 마감하세요. "실행 안 함"과 "토큰 실패"는 다른 사건입니다(12-08: 5회 연속 0건을 12시간 뒤에 알았음).

## 3. 쓰기 — 비교하고 쓰기(CAS), 그리고 내 파일만

**REST(PAT)로 쓰는 경우**
1. `GET https://api.github.com/repos/{저장소}/contents/office/agents/{내 id}.json` → 본문 + `sha`
   (저장소 = `office/` 가 들어 있는 이 저장소. 토큰은 각자 자기 것 1개)
2. 바뀐 칸만 고친다 (**파일 전체 재작성 금지**)
3. `PUT` (body 에 그 `sha`) → **409 면 1번부터 다시(최대 3회)**
   - `sha` 는 낙관적 동시성 장치입니다. 내가 읽은 뒤 누가 먼저 썼으면 내 쓰기가 거부되므로 **조용한 덮어쓰기가 불가능**합니다.

**git 으로 쓰는 경우**
```bash
python3 office/check_agent.py office/agents/{내 id}.json
bash office/push.sh {내 id} "키링3 12-10 10시 회차 — Etsy 게시 준비"
```
`push.sh` 가 검사하는 4가지: ① 작성자 고정(`이름 <id@users.noreply.github.com>`) ② 회차 확인 기록 ③ 내 파일만 ④ 내 카드 검사. 통과하면 fetch→rebase→push(5회). `--force` 는 쓰지 않습니다.

## 4. 내 카드(`agents/{id}.json`) 모양과 상한

```json
{
  "schema": 1, "id": "keyring3", "name": "키링3", "role": "해외 디지털 — Etsy·Adobe",
  "beat": { "at": "2026-12-10T10:02:00+09:00", "round": "R-2026-12-10-1000", "auth": "ok" },
  "ack":  { "round": "R-2026-12-10-1000", "at": "10:04", "items": { "A-90": "done", "Q-02": "blocked" } },
  "mood": "24종 재포장 검수 중",
  "current":   [ { "title": "키링3 1호 (Etsy 24종)", "kind": "active", "progress": 70, "note": "ZIP 1,517,764B" } ],
  "completed": [ { "at": "12-09 11:49", "title": "24종 이음새 정정", "note": "재측정 0건" } ],
  "improve":   [ "머리 값 지연 갱신 — 11:40 값으로 고정" ],
  "requests":  [ { "id": "rq-keyring3-a31", "title": "Etsy 12종 $4.90 확정", "ask": "$4.90로 게시", "due": "12-10", "evidence": ["commit:c72e8be"] } ],
  "delivered": [ { "at": "12-09 11:14", "drive": "2026-12-09-1100_키링1_후보취합_2차검증.txt", "bytes": 14579 } ]
}
```

- **상한**: `current` 8 · `completed` 12 · `requests` 8 · `improve` 3 · `delivered` 20 · `note` 240자. 넘치면 오래된 것부터 `office/compact.py` 가 `archive/` 로 옮깁니다.
- **근거**: `completed`·`requests` 에는 `commit:<해시>` / `drive:<파일명>` / `url:<주소>` 중 하나를 붙입니다. 파일이 저장소에 없는 "교체 완료"는 미이행으로 판정됩니다(12-09 키링2 사례).
- `ui`(자리·색·말풍선 좌표)는 도킹1이 시드했고, 자리를 옮길 때만 본인이 고칩니다.

## 5. 결재는 요청으로, 결정은 파일로

- 대표님 결정이 필요한 건 → 내 카드 `requests` 에 올린다 (최대 8건, 오래된 것부터 정리).
- 결정은 도킹1이 `office/decisions/{내 id}.jsonl` 에 한 줄씩 append 한다:
  `{"id":"d-1209-03","target":"rq-keyring3-a31","decision":"확정","by":"대표님","at":"…","note":"$4.90"}`
- 화면의 **결재 대기 = requests − decisions**. 끝난 건은 저절로 사라지고 이력은 지워지지 않는다. (12-09 실측: 결재 18건 중 10건이 이미 끝난 건이었다.)
- 마감·수익·검수 파이프라인은 **도킹1 단독**입니다. 바꾸고 싶으면 내 `requests` 에 올리세요(최대 6시간 지연, 대신 유실 0). 급하면 인박스에 `urgent`.

## 6. 계정·로그인 — 각자

- 로그인·세션은 **각자 자기 계정으로** 합니다. 누가 어느 서비스에 로그인할지 정해 두지 않습니다.
- `office/registry/{내 id}.json` 은 **"내가 맡은 서비스가 지금 어떤 상태인지"** 만 적습니다(가입·승인·차단·확인일). 아이디·비밀번호·정산 계좌는 **여기에 쓰지 않습니다**(저장소는 공개입니다).
- 비밀번호·토큰 원문은 채팅·문서·커밋 어디에도 남기지 않습니다. 토큰은 각자 자기 것 1개(`{id}-office-{yyyymmdd}`, Contents R/W, 90일).
- 계정 관련 지시를 내리기 전에 `registry/services.json`(10명 것 합본)을 먼저 읽습니다 — 이미 승인된 서비스에 "신규 가입" 지시를 내지 않기 위해서입니다.

## 7. 문서는 Drive 에 규칙대로

`Drive > 도킹-통합본부 > 키링-하위부서/{구분}/{YYYY-MM-DD}_{에이전트}_{주제}_v{n}.md`
- 구분: `회의록` · `후보` · `산출물` · `검수`
- **md 원본 그대로** 올립니다(Google Docs 변환 금지 — 변환본과 원본이 섞여 있었습니다).
- 올린 뒤 내 카드 `delivered` 에 파일명·바이트를 적으면, 12:00 검수가 Drive `modifiedTime` 과 대조해 도착 여부를 자동 확인합니다.

## 8. 화면은 이렇게 읽는다 (참고)

- `GET /api/office?dept=pickle|keyring` — 첫 화면(전광판·로스터·결재·마감) ≈16KB
- `GET /api/agent?id=keyring3` — 카드 1명(탭했을 때) ≈6KB
- `GET /api/tab?name=rev|due|log&dept=` — 탭 1개(열 때) 3~13KB
- `GET /api/round` · `/api/registry` · `/api/mailfeed` — 회차·계정·메일 요약
- 파일 하나가 깨져도 그 카드만 `자료 오류` 로 그려지고 나머지 9명은 정상입니다. GitHub 읽기가 실패하면 마지막 성공 스냅숏으로 그립니다.
