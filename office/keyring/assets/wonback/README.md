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

## 검사 4가지

| No | 재는 것 | 통과 기준 |
| --- | --- | --- |
| C1 | 320px 정상 텍스트 — `index.html`, `climate-card.html` | 가로 넘침 0px |
| C2 | 320px 텍스트 200% (기준 글자 16px→32px) — 두 페이지 | 가로 넘침 0px (360·390px은 참고 출력) |
| C3 | 세금 환급 경계 — `index.html`에 5,999,999 / 6,000,000 입력 | ₩480,000 + '₩10,900'·'₩6,000,000' 안내 / ₩490,900 + 안내 없음 |
| C4 | FAQPage JSON-LD — 두 페이지 | 화면 FAQ 9문항과 질문·답이 문자 단위로 같음 |

## 2026-12-15 라이브 실측

    8/8 통과 — 320px 넘침 0px · 텍스트 200% 넘침 0px · 환급 경계 5,999,999→₩480,000 / 6,000,000→₩490,900 · FAQPage 9문항

배포 커밋 `862773c` (climate-card 320px·200% 잔여 19px→0px, `.stat-grid.two` auto-fit).
