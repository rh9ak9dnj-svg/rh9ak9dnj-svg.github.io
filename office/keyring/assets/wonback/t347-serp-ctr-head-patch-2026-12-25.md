# T-347③ rq-doking3-serp-ctr 승인 즉시 적용용 — WonBack 랜딩 `index.html` `<head>` 4곳 교체 패치 (라이브 적용 0)

- 작성: 2026-12-25 KST · 도킹3 (`R-2026-12-25-1600` `T-347`③)
- 상태: **준비만 · 라이브 적용 0건** — `rq-doking3-serp-ctr` 결재 대기(`blocked`). `index.html` 변경 0(md5 `4e8463df861364079ec2458416e7c7db` 그대로).
- 패치 파일: `office/keyring/assets/wonback/t347-serp-ctr-head.patch` (2,838 B · md5 `c399bf29bb5ef25b5fc90d003c8ba491`)
- 문안 출처: `t343-calc-rate-serp-ctr-final-2026-12-25.md` §2 (권장안 A — 12-25 10:10 실측으로 최종 확정)
- 범위: `<title>` · `<meta name="description">` · `og:title`+`twitter:title` · `og:description`+`twitter:description` = 6줄(H1·본문·링크·JSON-LD·계산기 변경 0)

## 1. 전 → 후 (줄 번호는 `index.html` HEAD `4e8463df`)

| 줄 | 필드 | 전 | 후 | 자수 | 폭(px) |
| ---: | --- | --- | --- | ---: | ---: |
| 6 | `<title>` | `Korea Tax Refund Calculator (2026): What You Get Back` | `South Korea Tax Refund Calculator 2026: What You Get Back` | 53 → **57** | 536 → **584** |
| 7 | `<meta name="description">` | `Enter each receipt and see the refund you actually get in Korea — after the ₩15,000 minimum, the in-store caps and the operator fee. Free, no sign-up.` | `Enter a receipt: refund percentage you actually get back in Korea — ₩15,000 minimum, store caps and operator fee applied. Free, no sign-up.` | 150 → **139** | 963 → **904** |
| 12 | `og:title` | `Korea Tax Refund Calculator (2026)` | `South Korea Tax Refund Calculator 2026` | 34 → **38** | 338 → **386** |
| 13 | `og:description` | `Enter each receipt and see the refund you actually get in Korea, with the in-store caps and tier jumps applied.` | 새 meta description 과 동일 문장 | — | — |
| 22 | `twitter:title` | `Korea Tax Refund Calculator (2026)` | `South Korea Tax Refund Calculator 2026` | 34 → **38** | 338 → **386** |
| 23 | `twitter:description` | `Enter each receipt and see the refund you actually get in Korea, with the in-store caps and tier jumps applied.` | 새 meta description 과 동일 문장 | — | — |

자수 재확인(파이썬 `len()`): title 57 · description 139 · og/twitter title 38 — `t343` 표와 일치.

## 2. 검증 기록 (2026-12-25 KST · 저장소 루트에서)

| 검사 | 명령 | 결과 |
| --- | --- | --- |
| 패치 적용 가능 여부 | `git apply --check office/keyring/assets/wonback/t347-serp-ctr-head.patch` | **exit 0** (`Checking patch index.html...`), 경고·오류 0 |
| 변경량 | `git apply --numstat …` | `6 6 index.html` (삽입 6 · 삭제 6) |
| 임시 사본 적용 실측 | 저장소 밖 `scratch/` 사본에 `git apply` → 줄 diff | 바뀐 줄 **6·7·12·13·22·23 뿐**, 497줄 → 497줄, `</head>` 이후(128행~) **완전 동일**(H1·본문 0) |
| 라이브 파일 무변경 | `md5sum index.html` | 검증 전후 모두 `4e8463df861364079ec2458416e7c7db` — 라이브 저장소 `index.html` 수정 0 |

## 3. 승인 뒤 적용 순서 (1커밋)

```bash
# 저장소 루트에서
git apply office/keyring/assets/wonback/t347-serp-ctr-head.patch
git diff --stat                      # index.html | 6 +- 6 +-  (다른 파일 0)
python3 office/check_all.py          # 실패 0
# 커밋 1개 → push.sh doking3 → 배포(또는 Pages 반영 대기)
# 배포 뒤 라이브 확인:
#   curl -s https://rh9ak9dnj-svg.github.io/ | grep -E '<title>|name="description"|og:title|twitter:title'
python3 office/keyring/assets/wonback/regression.py   # 회귀 16/16
# 롤백: git revert <커밋>  또는  git apply -R office/keyring/assets/wonback/t347-serp-ctr-head.patch
```

적용 뒤 카드 `completed` 에 전/후 자수·폭, 라이브 HTML 확인, 회귀 16/16 을 기록한다(rollback: 1커밋 revert).
`guide-boost`(retainer-floor/guide·about·홈 첫 문단)와 승인 순서가 겹치면 **같은 배포에 얹되 커밋은 분리**한다(§2 에서 각각 롤백할 수 있게).
