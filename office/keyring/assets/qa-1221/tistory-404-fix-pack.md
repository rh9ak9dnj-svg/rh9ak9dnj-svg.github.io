# 티스토리 404 원인 규명 · 조치 팩 (2026-12-21)

- GSC 알림 메일 `1a29591cebf90f4d` (2026-12-21 07:28 KST) — "찾을 수 없음(404) 일부 미해결"
- 실측 시각: 2026-12-21 09:30~09:50 KST · 공개 화면만(관리자 로그인 DKAPTCHA 차단)
- 검사 도구: `analysis/tistory_link_check.py` (신설) ⇒ 결과 JSON `tistory-link-check-1221.json`

## 1. 실측 결과
| 항목 | 값 |
|---|---|
| 사이트맵 URL | 45개 (글 36) — 200 아님 **0** |
| 공개 글 내부 링크 | 264개 — 200 아님 **18개** |
| 404 ① 글 링크 | 1개 URL ← 공개 글 **3편**(16 · 31 · 52)에서 링크 |
| 404 ② 태그 링크 | 17개 URL ← 공개 글 **36편 전부**의 사이드바 태그 위젯에서 링크 |

### 404 ① — 글 49 링크 slug 오타 1건
- 404 URL: `https://daily-saving-note.tistory.com/entry/2단계-인증-켜기-전에-정할-세-가지와-잠금-대비`
- 실제 글 49 slug (200): `.../entry/2단계-인증-켜기-전에-정할-세-가지와-잠김-대비` (「2단계 인증, 켜기 전에 정할 세 가지와 잠김 대비」)
- 링크가 있는 글: **16** (구글 저장공간 15GB 정리) · **52** (휴대폰 분실) · **31** (스미싱 링크 눌렀을 때)
- 원인: 세 글의 「함께 읽으면 도움되는 생활 행정 글」 내부 링크가 `잠금`으로 적혀 있고, 실제 글 제목·slug 는 `잠김`.
- 조치(로그인 후 3분): 세 글 편집 → 본문의 `%EC%9E%A0%EA%B8%88-%EB%8C%80%EB%B9%84` → `%EC%9E%A0%EA%B9%80-%EB%8C%80%EB%B9%84` 로 치환(아래 HTML 그대로 교체).

교체 전:
```html
<a href="https://daily-saving-note.tistory.com/entry/2%EB%8B%A8%EA%B3%84-%EC%9D%B8%EC%A6%9D-%EC%BC%9C%EA%B8%B0-%EC%A0%84%EC%97%90-%EC%A0%95%ED%95%A0-%EC%84%B8-%EA%B0%80%EC%A7%80%EC%99%80-%EC%9E%A0%EA%B8%88-%EB%8C%80%EB%B9%84" target="_blank" rel="noopener">2단계 인증 켜기 전에 정할 세 가지와 잠금 대비</a>
```
교체 후:
```html
<a href="https://daily-saving-note.tistory.com/entry/2%EB%8B%A8%EA%B3%84-%EC%9D%B8%EC%A6%9D-%EC%BC%9C%EA%B8%B0-%EC%A0%84%EC%97%90-%EC%A0%95%ED%95%A0-%EC%84%B8-%EA%B0%80%EC%A7%80%EC%99%80-%EC%9E%A0%EA%B9%80-%EB%8C%80%EB%B9%84" target="_blank" rel="noopener">2단계 인증 켜기 전에 정할 세 가지와 잠김 대비</a>
```

### 404 ② — 사이드바 랜덤 태그 위젯의 고아 태그 17개
스킨 HTML 의 `<s_random_tags>` 위젯이 모든 공개 글에 30개 태그를 출력하는데, 그중 17개는 공개 글이 없는 태그(비공개/예약 글에만 붙은 태그)라 `/tag/...` 페이지가 404 를 준다.

404 태그 17개: 고용24, 구글플레이 구독취소, 구독 자동결제, 맥 미리보기 PDF 암호, 서류 스캔, 스마트폰 앱 권한, 에어팟 한쪽 무음, 위치 권한, 윈도우 복원 지점, 이어폰 연결 안됨, 인감증명 대체, 좌우 소리 균형, 출생신고 과태료, 출생신고 온라인 신청, 카드 정기결제, 훈련비 자기부담, Acrobat PDF 보호

조치 옵션(로그인 후):
- **A (가장 빠름, 1분)**: `꾸미기 > 스킨 편집 > HTML 편집`에서 아래 블록을 삭제(또는 주석 처리)
```html
                <s_sidebar_element>
                  <!-- 태그 -->
                  <div class="tags">
                    <h2>태그</h2>
                    <s_random_tags>
                      <a href="[##_tag_link_##]">[##_tag_name_##]</a>
                    </s_random_tags>
                  </div>
                </s_sidebar_element>
```
- **B (권장 — 태그 링크는 유지)**: 위 `<s_random_tags>` 블록을 검증된 200 태그 13개 정적 목록으로 교체
```html
                <s_sidebar_element>
                  <!-- 태그 -->
                  <div class="tags">
                    <h2>태그</h2>
                      <a href="/tag/%ED%86%B5%EC%8B%A0%EC%82%AC%20%EB%B6%84%EC%8B%A4%EC%8B%A0%EA%B3%A0">통신사 분실신고</a>
                      <a href="/tag/%EB%B3%B5%EC%A7%80%EB%A1%9C">복지로</a>
                      <a href="/tag/%EA%B1%B4%EA%B0%95%EB%B3%B4%ED%97%98%EB%A3%8C">건강보험료</a>
                      <a href="/tag/%EC%9D%80%ED%96%89%EB%B2%95%20%EC%A0%9C30%EC%A1%B0%EC%9D%982">은행법 제30조의2</a>
                      <a href="/tag/%EC%A0%84%EC%84%B8%EB%B3%B4%EC%A6%9D%EA%B8%88%20%EB%B0%98%ED%99%98%EB%B3%B4%EC%A6%9D%20%EC%A1%B0%EA%B1%B4">전세보증금 반환보증 조건</a>
                      <a href="/tag/%EC%A0%84%EC%9E%85%EC%8B%A0%EA%B3%A0">전입신고</a>
                      <a href="/tag/%EC%B0%A8%EC%83%81%EC%9C%84%20%EA%B0%90%EB%A9%B4">차상위 감면</a>
                      <a href="/tag/%EC%86%8C%EB%93%9D%EC%9D%B8%EC%A0%95%EC%95%A1">소득인정액</a>
                      <a href="/tag/%EC%9E%84%EC%9D%98%EA%B3%84%EC%86%8D%EA%B0%80%EC%9E%85%20%EC%8B%A0%EC%B2%AD%EA%B8%B0%ED%95%9C">임의계속가입 신청기한</a>
                      <a href="/tag/%EC%8B%A4%EC%86%90%20%EC%9E%90%EA%B8%B0%EB%B6%80%EB%8B%B4">실손 자기부담</a>
                      <a href="/tag/%EA%B8%88%EC%9C%B5%EC%86%8C%EB%B9%84%EC%9E%90%20%EB%B3%B4%ED%98%B8%EB%B2%95">금융소비자 보호법</a>
                      <a href="/tag/%EA%B8%88%EB%A6%AC%EC%9D%B8%ED%95%98%20%EC%8B%A0%EC%B2%AD%20%EC%84%9C%EB%A5%98">금리인하 신청 서류</a>
                      <a href="/tag/%EC%A4%91%EB%8F%84%EC%83%81%ED%99%98%EC%88%98%EC%88%98%EB%A3%8C">중도상환수수료</a>
                  </div>
                </s_sidebar_element>
```
- **C**: 비공개 글에서 위 17개 태그를 정리(관리자 글 편집 17편 필요 — 시간이 오래 걸림).

## 2. 왜 지금 터졌나
- 공개 글 36편은 12-21 07:00 35번 공개로 늘었고, 12-19 에 넣은 GSC 소유권 복구 + 색인 요청으로 Googlebot 이 사이트를 다시 훑었다.
- 위 18개 404 는 12-19 스냅샷(`work/qa-1219/all/p05·p08·p11.html`)에도 이미 링크가 있었다 — 새로 생긴 것이 아니라 이번에 GSC 가 메일로 알린 것.

## 3. 재발 방지
- `analysis/tistory_link_check.py` 신설: 사이트맵 전체 + 공개 글 내부 링크(태그·카테고리 포함)의 HTTP 상태를 검사. 종료 코드 2 = 404 있음. 글 보강·제목 변경 뒤에 매번 실행.
- 제목을 바꿀 때 slug 가 따라 바뀌는지 확인: 글 49 처럼 제목을 고치면 URL slug 가 바뀌어 기존 내부 링크가 깨질 수 있으므로, 제목 수정 뒤에는 위 검사기를 돌린다.
