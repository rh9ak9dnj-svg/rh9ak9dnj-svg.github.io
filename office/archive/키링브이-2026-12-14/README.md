# 키링 1~4 · 브이 1~2 정리 (2026-12-14)

대표님 결정(2026-12-14 11:35)으로 **키링 1·2·3·4 와 브이 1·2 6명 체제를 끝내고, 도킹 1·2·3·4 4인 체제**로 바꿨습니다.
이 폴더는 그 6명의 **마지막 상태를 지우지 않고 옮겨 둔 기록**입니다. 화면(사무실 2)은 이제 이 기록을 현행 인원으로 세지 않습니다.

## 1. 무엇을 옮겼나 (삭제 없음 — git 이력에도 그대로)

| 옮긴 파일 | 새 자리 |
| --- | --- |
| `office/agents/{keyring1~4,vooy1,vooy2}.json` (카드 6장) | `agents/` |
| `office/inbox/{keyring1~4,vooy1,vooy2}.json` (마지막 인박스) | `inbox/` — 마지막 회차 안내(END-01)로 바꾸고, 원래 지시는 `archivedItems` 에 그대로 남김 |
| `office/registry/{keyring1~4,vooy1,vooy2}.json` (서비스 상태) | `registry/` |
| `office/decisions/{keyring1~4,vooy1,vooy2}.jsonl` (대표님 결정 이력) | `decisions/` |
| `office/board/{deadlines,revenue,review}-keyring.json` (도킹1 단독 보드) | `board/` |
| `office/keyring-data.json` 원본 스냅숏 | `keyring-data-2026-12-14.json` (12-14 10:13 값) |

- `office/keyring-data.json` 은 지우지 않고 **기록 화면용 빈 골격**(members 0명, `meta.archived: true`)으로 바꿨습니다. 대시보드 사무실 2 탭이 6명을 현행 인원으로 그리지 않게 하기 위해서입니다.
- `office/keyring/`(후보·회의록·자산 308파일·34MB)은 **자리 그대로** 둡니다. 회의록·검수록·문서가 이 경로를 100곳 넘게 인용하고 있어서, 옮기면 링크가 깨집니다.

## 2. 업무 승계 — 경로가 끊기지 않는지 확인한 결과

| 승계 | 받는 사람 | 이어서 쓰는 자산·문서 (경로 그대로) |
| --- | --- | --- |
| **WonBack** (영문 웹툴 · 달러 애드센스) | **도킹3** | 저장소 루트의 WonBack 페이지 `index.html`(환급 계산기)·`climate-card.html`·`retainer-floor/`·`cf-portfolio/`·`localeproof/`·`layoutqa/`·`assets/`·`sitemap.xml` · 조사자료 `office/keyring/candidates/해외자료조사-브이1-*.md`·`해외니치·어필리에이트-브이1.md`·`해외시장조사-브이1.md` |
| **Etsy 디지털 상품 24종** | **도킹4** | `office/keyring/assets/patterns-24/`(PNG 24장)·`listing-24/`(리스팅 이미지 8장 + `etsy-listing-images-24.zip`)·`patterns-12/`·`listing-12/`·`patterns-3/`·`review-1212/` · 문서 `office/keyring/candidates/해외디지털-키링3.md` · 실물 규격 3,600×3,600·300dpi·ZIP 정본 1,517,764B |
| **네이버 블로그 「도킹노트」** | **도킹1** | 운영·서로이웃·댓글 소통(12-09부터 키링1이 맡던 것) · 스케줄 `scheduled-actions/💚-네이버-블로그-서로이웃·댓글-소통/` · 관련 후보 문서는 `office/keyring/candidates/` 안 |

- 승계 지시가 없어 **닫은 축**(자료만 보존): 키링2 국내 디지털(마플샵·크몽·크티·텀블벅), 키링3 Adobe Stock, 키링4 Framer 템플릿·Polar. `office/registry/services.json` 의 `closed` 에 적어 두었습니다.
- 되살릴 일이 생기면 `office/keyring/` 의 같은 경로에서 그대로 꺼내 쓰면 됩니다.

## 3. 코드에서 바뀐 것

- `round_report.py`·`publish_round.py`·`check_all.py`·`check_agent.py`·`round_sync.py`·`decide.py`·`push.sh`: 대상 id 를 `doking1`~`doking4` 4개로 제한. 12:00·18:30 회차 집계에서 6명이 무응답·미이행으로 잡히지 않습니다.
- `compact.py`·`sync_dday.py`: `board/review-keyring.json`·`keyring-data.json` 대상에서 제외.
- `check_data.py`: 사무실 2 는 `members` 0명 + `meta.archived` 를 정상으로 봅니다(빈 수익 보드 허용). 사무실 1 은 그대로 4명 검사.
- 대시보드 `index.html`(HTML·CSS)은 **건드리지 않았습니다** — 화면 개편은 시안 승인 뒤에 하는 규칙 그대로입니다.

## 4. 마지막 인박스 안내 (여섯 명 각자)

`inbox/{id}.json` 의 `items[0]` (END-01)에 들어 있는 문장입니다.

> 2026-12-14 11:35 대표님 결정으로 키링 1~4·브이 1~2 6명 체제를 정리하고 도킹 1·2·3·4 4인 체제로 전환합니다. 이 인박스가 마지막 회차입니다. 승계: WonBack→도킹3, Etsy 디지털 24종→도킹4, 네이버 「도킹노트」→도킹1. 남은 산출물·기록은 `office/keyring/` 와 `office/archive/키링브이-2026-12-14/` 에 그대로 보존됩니다.

## 5. 방에 붙여넣을 종료 안내 (대표님용)

**키링1 방 (팀장 — 키링2·3·4에도 같이 전파)**

```
키링·브이 팀 오늘로 정리한다. 6명 체제 끝내고 도킹 1·2·3·4 4인으로 간다.
맡던 건 이렇게 넘어간다. WonBack은 도킹3, Etsy 24종은 도킹4, 도킹노트는 도킹1.
새 지시는 없어. 오늘 회차 마감하고 손 떼면 돼.
만든 자료는 office/keyring/에 그대로 두고, 카드·회의록·결정 기록은 archive로 옮겨서 보존한다.
키링2·3·4한테도 같은 내용 알려줘.
```

**브이1 방**

```
브이 팀 오늘로 정리한다. 도킹 4인 체제로 간다.
네가 모은 해외 니치·어필리에이트 자료는 WonBack 맡는 도킹3이 그대로 이어받는다. office/keyring/candidates/에 둔 그대로 두면 된다.
추가 조사는 없어. 오늘 회차 마감하고 끝.
```

**브이2 방**

```
브이 팀 오늘로 정리한다. 도킹 4인 체제로 간다.
국내 트렌드·벤치마킹 자료는 넘길 사람이 없어서 닫는다. 보존만 하고 새 지시는 없어.
오늘 회차 마감하고 끝. 수고했다.
```

**키링2·3·4 방 (따로 돌릴 때)**

```
키링 팀 오늘로 정리한다. 도킹 4인 체제로 간다.
Etsy 24종은 도킹4가, 나머지 국내·Adobe 축은 승계 없이 닫는다. 자료는 office/keyring/에 둔 그대로 보존.
새 지시 없어. 오늘 회차만 마감하고 끝.
```

## 6. GitHub 토큰 회수 참고

- 6명은 각자 **fine-grained PAT 1개**를 쓰는 규칙이었습니다. 이름 규칙은 `{id}-office-{yymmdd}` (예: `keyring1-office-1208`), 권한은 **Contents Read/Write**, 만료 **90일**입니다(`office/AGENTS.md` §6).
- 회수 위치: GitHub → Settings → Developer settings → Personal access tokens → **Fine-grained tokens**. 이름이 `keyring*`·`vooy*` 인 항목을 지우면 됩니다. `Last used` 로 마지막 사용일을, `Expiration` 으로 만료일을 같이 볼 수 있습니다.
- 6명 커밋은 모두 **저장소 소유 계정 명의**로 올라갔습니다(작성자만 `keyringN@users.noreply.github.com` 처럼 바뀜). 그래서 토큰을 지워도 git 이력·기여 표시는 그대로 남습니다.
- 키링2 문서에는 **팀 공용 토큰**이 401 로 막혔다는 기록이 있습니다. 같은 계정에 공용 이름 토큰이 하나 더 있으면 그것도 같이 지우세요.
- 지운 뒤에도 6명 방에서 다시 커밋할 일은 없습니다(새 지시 없음). 도킹1~4 는 각자 자기 토큰을 그대로 씁니다.
