# WonBack 회귀 점검 스크립트

WonBack(`/`, `/climate-card.html`)을 회차마다 손으로 재지 않기 위한 검사기입니다.
2026-12-15 T-224로 신설했고, 도킹1 검수도 이 파일 하나로 라이브 상태를 확인할 수 있습니다.

    # 라이브 URL (기본 https://rh9ak9dnj-svg.github.io/)
    python3 office/keyring/assets/wonback/regression.py

    # 저장소 파일 그대로 (file://)
    python3 office/keyring/assets/wonback/regression.py --local

    # 결과를 JSON 으로 남기기
    python3 office/keyring/assets/wonback/regression.py --json downloads/wonback-regression.json

브라우저는 Playwright의 Chromium을 씁니다. PATH에 없으면 `WONBACK_CHROME=<실행 파일>`로 지정합니다
(공유 라이브러리를 따로 두는 환경은 `LD_LIBRARY_PATH`도 함께 넘깁니다).
종료 코드는 0(전부 통과) / 1(실패) / 2(브라우저 없음)입니다.

## 검사 5가지

| No | 재는 것 | 통과 기준 |
| --- | --- | --- |
| C1 | 320px 정상 텍스트 — `index.html`, `climate-card.html` | 가로 넘침 0px |
| C2 | 320px 텍스트 200% (기준 글자 16px→32px) — 두 페이지 | 가로 넘침 0px (360·390px은 참고 출력) |
| C3 | 세금 환급 경계 — `index.html`에 5,999,999 / 6,000,000 입력 | ₩480,000 + '₩10,900'·'₩6,000,000' 안내 / ₩490,900 + 안내 없음 |
| C4 | FAQPage JSON-LD — 두 페이지 | 화면 FAQ 9문항과 질문·답이 문자 단위로 같음 |
| C5 | 표 내부 가로 넘침 — 두 페이지 모든 `<table>` (320px·100% / 320px·200%) | 표가 보이는 상자(`.table-wrap`)보다 넓지 않음 (≤ 1px) |

C5를 표 자신의 `scrollWidth - clientWidth`로만 재면 안 됩니다. 넘치는 표도
`clientWidth == scrollWidth`(표는 자기 내용만큼 이미 넓어진 상태)라 0이 나오고,
12-15 배포본에서 이 값이 실제로 0이었습니다. 그래서 **표 폭 − 상자 폭**과
**상자 `scrollWidth - clientWidth`** 를 함께 재고 셋 중 큰 값을 판정에 씁니다.
실패하면 어느 표가 몇 px 넘었는지(표 폭/상자 폭)를 같이 출력합니다.

## 2026-12-16 라이브 실측 (T-239)

    12/12 통과 — 320px 넘침 0px · 텍스트 200% 넘침 0px · 표 내부 넘침 0px · 환급 경계 5,999,999→₩480,000 / 6,000,000→₩490,900 · FAQPage 9문항

같은 C5를 **수정 전 12-15 배포본**에 돌린 값(고치기 전 상태를 잡는지 확인):

| 페이지 | 100% | 200% |
| --- | --- | --- |
| `index.html` (표 5개) | 최대 **46px** (#3 290/244) | 최대 **382px** (#0 385 · #1 281 · #2 565 · #3 554 · #4 569 / 상자 238·172) |
| `climate-card.html` (표 3개) | 최대 **15px** (#2 293/278) | 최대 **328px** (#0 431 · #1 450 · #2 566 / 상자 238) |

수정 뒤에는 320px·100%와 200% 모두 표가 1열 카드로 접혀 **표 내부 넘침 0px**입니다.
300~1440px을 40px 간격으로, 100%·200% 두 배율에서 훑은 값도 전부 0px입니다.

## 표가 1열 카드로 접히는 조건 (T-239)

`assets/styles.css`의 `.table-wrap`은 컨테이너 질의 상자(`container-type: inline-size`)이고,
`@container (max-width: 26rem)`에서 표를 1열 카드로 폅니다(행 하나 = 카드 하나,
셀 하나 = '항목 — 값' 한 줄, 항목 이름은 각 `<td>`의 `data-label`).
질의 단위가 `rem`(루트 글자 크기)이라 **텍스트를 200%로 키우면 같은 폭에서도** 카드로 접힙니다
(body 글자 크기가 px 고정 17px이라 `em`은 확대를 따라가지 않습니다).
`@container (max-width: 14rem)`에서는 항목과 값을 위아래로 쌓습니다 — 320px·200%가 이 경우입니다.
표의 정보는 그대로 두고 보기만 바꾸므로, 표를 새로 넣을 때는 **각 `<td>`에 `data-label`을 달아야** 합니다.

- 12-16 커밋: 표 8개(항목-값 라벨 추가), '환급 구간' 표는 4열 → 2열 14행으로 정리, `styles.css` v=1216.
