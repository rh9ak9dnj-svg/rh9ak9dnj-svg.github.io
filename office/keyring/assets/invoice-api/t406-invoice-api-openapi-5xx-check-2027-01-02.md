# T-406③ 3호 Invoice Core API — OpenAPI 오류 계약 `5XX` 누락 점검·로컬 패치 (2027-01-02)

- 작성: 2027-01-02 10:12 KST · 도킹3 · 회차 `R-2027-01-02-1000` · 인박스 `T-406`③ (개선 1건)
- 비용 **0원** · **로컬 패치·검증 문서만** · 공개 저장소 push 0 · 라이브 배포·수정 0 · 공개 사이트(5호 WonBack) 수정 0
- 대상: `projects/global-invoice-api` (공개 저장소 `global-invoice-api`, 기준 커밋 `fc83a3f` · 2027-01-01 12:13 KST)
- 왜 이 1건인가: Q-07 WonBack 4패치(§#arrival 앵커 포함)는 이미 승인 대기 중이라 같은 길을 겹쳐 만들지 않고, 3호 공개 API 문서에서 실제로 빠진 계약 1곳을 골랐습니다.

## 1. 발견 — 오류 계약이 4XX만 선언하고 5XX가 0개

| 확인 대상 | 결과 |
|---|---|
| 저장소 `docs/openapi.json` (fc83a3f · 20,201B · md5 `c8f6f7dfdd017f7d3681b2cdd308d662`) | 오퍼레이션 7개 전부 `4XX` 있음 · **`5XX` 0개** |
| 라이브 `GET https://invoice-core-api.onrender.com/openapi.json` (01-02 10:10 KST) | 1차 502 0.57s(콜드 no-deploy) → 10초 뒤 2차 **200** 20.32s · 11,815B · md5 `c3ec09ef4ed53893810a74d21109156e` · 파싱 결과 = fc83a3f `docs/openapi.json` 과 **동일** · 오퍼레이션 7 · `4XX` 7 · **`5XX` 0** |
| OpenAPI `ErrorEnvelope` 설명 | “Every **4xx/5xx** answer has this shape. …” |
| README §4 | 제목 “Error contract (**4xx**)”, 코드 표에 `INTERNAL` (**500**, `retryable: true`) · `SERVICE_UNAVAILABLE` (**503**, `retryable: true`) 명시 |

**어긋난 점**: 문서 계약(4xx/5xx 모두 같은 봉투)과 달리 OpenAPI는 4XX만 선언합니다. OpenAPI로 클라이언트를 생성하는 구매자는 500 `INTERNAL`·503 `SERVICE_UNAVAILABLE` 응답의 타입을 `ErrorEnvelope`가 아닌 미지의/빈 본문으로 타이핑하게 됩니다(둘 다 `retryable: true`라 재시도 판단에도 필요).

## 2. 패치 내용 — 4파일 · 95 insertions / 2 deletions

`office/keyring/assets/invoice-api/t406-patch-openapi-5xx-error-contract.patch` (7,129B · md5 `2c3461a6b6734a4903bfe86dcc904fb5`)

| 파일 | 변경 |
|---|---|
| `invoice_core/api.py` | `_public_openapi()` 응답 루프에 `responses["5XX"]` 추가 — `$ref: #/components/schemas/ErrorEnvelope`, 설명 “The same error envelope for server-side failures: INTERNAL (500, retryable: true) and SERVICE_UNAVAILABLE (503, retryable: true).” |
| `tests/test_openapi.py` | 기존 오류 계약 테스트에 7개 오퍼레이션 전부 `5XX` 존재 · `$ref == ErrorEnvelope` · 설명에 `INTERNAL`·`SERVICE_UNAVAILABLE`·`retryable: true` 포함 검사 추가 |
| `README.md` | 제목 `Error contract (4xx)` → `Error contract (4xx/5xx)` · OpenAPI가 모든 오퍼레이션에 `4XX`·`5XX` 같은 봉투를 선언한다는 문장 1개 추가 |
| `docs/openapi.json` | `python3 scripts/export_openapi.py` 재생성 — 20,201B md5 `c8f6f7df…` → **22,945B md5 `c17618f36249e590d3d8f7f30e9eafb2`** (70줄 증가) |

## 3. 로컬 검증 (fc83a3f 작업 트리에 패치 적용 → 검증 → 원복)

| 검증 | 결과 |
|---|---|
| 기준선 `python3 -m pytest` (패치 전 fc83a3f) | 통과 (335) |
| 패치 적용 후 `python3 -m pytest` | **335 passed in 7.45s** (실패 0) |
| `python3 scripts/export_openapi.py` | `wrote docs/openapi.json (7 paths)` |
| 스캔 — 오퍼레이션별 응답 키 | `/health` GET · `/v1/formats` GET · `/v1/parse/invoice` POST · `/v1/parse/einvoice` POST · `/v1/export/csv` POST · `/v1/validate/invoice` POST · `/v1/validate/tax-id` POST — **7/7** `5XX → #/components/schemas/ErrorEnvelope` |
| 원복 후 `git status --short` | 출력 0 (clean) · `git -C projects/global-invoice-api log -1` = `fc83a3f` 그대로 |
| 원복 후 `git apply --check t406-patch-openapi-5xx-error-contract.patch` | **exit 0** |

## 4. 경계 확인 (오늘 하지 않은 것)

- `global-invoice-api` 원격 push·PR·Render 배포·라이브 수정 **0** (로컬 클론은 fc83a3f clean 상태로 원복)
- 5호 WonBack 등 공개 사이트 수정 **0** · 스케줄/리스팅/요금제 변경 **0** · 비용 **0원**
- 라이브 `/openapi.json` 확인은 읽기 전용 GET 1회(재시도 포함 2회)뿐

## 5. 다음 단계 (승인·다음 48h 회차 몫)

1. 패치 적용: `git -C projects/global-invoice-api apply office/keyring/assets/invoice-api/t406-patch-openapi-5xx-error-contract.patch` (기준 `fc83a3f`)
2. `python3 -m pytest`(335) → `scripts/export_openapi.py` → 커밋 → 배포
3. 배포 뒤 라이브 `GET /openapi.json` 에서 7/7 오퍼레이션 `5XX`(ErrorEnvelope) 확인 — 그때 `docs/deploy.md`·README에 라이브 실측 시각을 남김

## 6. 근거 파일

- `office/keyring/assets/invoice-api/t406-patch-openapi-5xx-error-contract.patch` (패치 원문 · 7,129B)
- `office/keyring/assets/invoice-api/t406-openapi-5xx-verify.json` (기준·패치 후 스캔 · pytest 결과)
- 라이브 실측 응답: `curl https://invoice-core-api.onrender.com/openapi.json` (01-02 10:10 KST · 11,815B · md5 `c3ec09ef4ed53893810a74d21109156e`)
