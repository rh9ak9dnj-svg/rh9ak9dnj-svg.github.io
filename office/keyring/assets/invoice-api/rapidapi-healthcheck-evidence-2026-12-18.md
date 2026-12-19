# T-277 — RapidAPI Health check 60초 개선 증거 (2026-12-18)

3호 Invoice Core API 의 RapidAPI 공개 리스팅에서 **Health check 가 12-11 이후 매일 실패**하던 원인(HTTP 스텝 기본 타임아웃 15,000ms < Render 무료 콜드 기동 12~17초)을 찾아 **Timeout override 60초**로 올린 작업의 화면 증거 모음이다.
캡처는 전부 2026-12-18 14:14~14:16 KST, 브라우저로 RapidAPI Studio·공개 리스팅을 직접 열어 확인했다. 계정 헤더·아바타·Provider 사이드바는 잘라낸 사본이라 화면 안에 이메일·실명·API 키가 없다(A-94·A-95).

## 1. 변경 전 → 변경 후 실행 결과 (Studio → Tests → API Healthcheck → Results)

![Healthcheck results before/after](rapidapi-healthcheck-results-before-after-2026-12-18.png)

| Created | Trigger | 결과 | Execution Time | 비고 |
|---|---|---|---:|---|
| Today at 12:35 PM | manual | **Successful** | **17,511 ms** | **콜드 실증** — 20분 무트래픽 뒤 실행. 옛 15초 타임아웃이면 실패할 값 |
| Today at 12:14 PM | manual | Successful | 369 ms | 웜 |
| Today at 11:54 AM | manual | Successful | 307 ms | 웜 |
| Today at 11:51 AM | manual | Successful | 428 ms | 60초 저장 직후 첫 실행(웜) |
| Today at 11:05 AM | scheduled | Failed | 15,041 ms | **변경 전** — 15,000ms 에서 잘림 |
| Yesterday at 11:05 AM | scheduled | Failed | 15,066 ms | 변경 전 |
| Yesterday at 11:05 AM | scheduled | Failed | 15,086 ms | 변경 전 |
| Last Wednesday at 11:05 AM | scheduled | Failed | 15,101 ms | 변경 전 |
| Last Tuesday at 11:05 AM | scheduled | Failed | 15,064 ms | 변경 전 |
| Last Monday at 11:05 AM | scheduled | Failed | 15,064 ms | 변경 전 |

- 변경 전 6회(원래 10회) 전부 **Failed**, 실행시간 15,041·15,064·15,064·15,086·15,101·15,066ms = 전부 15,000ms 타임아웃에서 잘린 값.
- 변경 후 4회 **Successful** — 428 / 307 / 369ms(웜)와 **17,511ms(콜드)**. 15,000ms 를 넘긴 실행이 통과한 것이 60초 설정이 실제로 걸렸다는 증거다.

## 2. 설정 화면 — HTTP GET 스텝 Options → Timeout override 60 seconds

![Healthcheck timeout 60s](rapidapi-healthcheck-timeout-60s-2026-12-18.png)

- 테스트 플로우: `GET https://invoice-core-api.onrender.com/health` → `ASSERT EQUALS apiResponse.status must equal 200`
- Http get → Options → **Timeout override 60 seconds** 저장(11:51 이전). `All changes saved` 상태.
- 테스트 전체 타임아웃(300초)은 원래 있었지만 **스텝 단위 기본 15초**가 먼저 걸려 실패했고, 스텝 타임아웃을 60초로 고쳤다.

## 3. Hub Listing → General — Health Check Status: SUCCESS

![Hub Listing health check SUCCESS](rapidapi-hublisting-healthcheck-success-2026-12-18.png)

- Health Check URL: `https://invoice-core-api.onrender.com` + `/health`
- **Health Check Status: SUCCESS** — 마지막 실행 2026-12-18 12:35:47(위 콜드 17,511ms 실행).
- 같은 화면에서 Base URL `https://invoice-core-api.onrender.com` 유지 확인.

## 4. 공개 리스팅 현황 (14:16 KST 실측)

![Public listing metrics and plans](rapidapi-public-listing-metrics-plans-2026-12-18.png)

- 지표: **8.8 Popularity · 100% Service Level · 810ms Latency · 44% Test** (평점 0)
  - Test 는 12-18 12:04 39% → 현재 **44%** (12-16 45% · 12-13 53% · 12-11 64%).
- Pricing 플랜: **$0.00 BASIC / $0.00 BASIC Deprecated / $29.00 PRO ⭐️** — 두 번째는 `Deprecated` 표기 그대로 노출.
- 구독자(Provider info): 1 (BASIC).
- 문서(Docs) 콜드스타트 문단은 12:04 저장본 그대로: "about 12–17 s — measured 12.43 s on 2026-12-18 and 14.4–17.4 s on 2026-12-17 … health check … 60 s timeout".

## 5. 승인 뒤 실행할 공개 변경 (이번 회차에는 하지 않음)

리스트 첫 문단에 **"무료 인스턴스라 첫 응답이 최대 20초 걸릴 수 있다"** 를 넣어 구매자가 Test 실패로 오해하지 않게 하는 문구 변경은 공개 리스팅 변경이라 임의로 실행하지 않았다. 같은 결재 카드 **`rq-doking3-deprecatedplan`** (요금표의 `$0 BASIC Deprecated` 정리)에 한 묶음으로 기록했다.

## 6. 참고 — 저장소 기록

- 3호 저장소 `docs/deploy.md` §9.6(타임아웃 실패 원인·60초 수정·17,511ms 콜드 실증) · §9.7(공개 Docs 수치 정정)
- 커밋: `e4636aa`(§9.6 콜드 실증), `277de1d`(§9.7 문서 수치), `cdfb15c`(GB/XI VAT)

## 7. 후속 — 12-19 11:05 scheduled 재측정 (T-287)

이 설정 뒤 첫 scheduled 실행 결과와 공개 지표 재측정은 `rapidapi-healthcheck-evidence-2026-12-19.md` 에 기록했다 — 12-19 11:05 scheduled **Successful 13,510ms**, Health Check Status SUCCESS(마지막 실행 11:05:06), 공개 Test 44% → **42%**·8.8·100%·810ms.
