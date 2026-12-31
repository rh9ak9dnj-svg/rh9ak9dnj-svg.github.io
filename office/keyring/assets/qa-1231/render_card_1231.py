#!/usr/bin/env python3
"""@doking.note 12-31 무링크 일반 글 — 한파(-13℃)·결빙 대비 차량 워셔액 4:5 카드 (1080x1350).

카드 가독성 최소 규격(§6): 헤드라인 >=72 · 본문 행·값 >=40 · 박스 본문 >=34 · 섹션 라벨 >=28 · 출처 >=26
보조 회색 (110,104,95) on (247,244,239) = 5.03:1
근거:
- 기후에너지환경부 고시 제2026-215호(2026-09-01 시행) 별표 2 — 자동차용 워셔액 원액 어는점 -25.0℃ 이하
- 산업통상자원부 기술표준원 보도자료(2016-12-09) — 비KS 워셔액 9개 중 5개(55%) 어는점 미달(-10~-20℃)
- 현대자동차 취급설명서 · 한국교통안전공단 — 언 유리·와이퍼 블레이드에 와이퍼 작동 금지, 워셔액 얼었을 때 분사 반복 금지
- 소낙스 더 뷰 워셔액 제품 고시정보 — 어는점 -25℃ 이하, 에탄올, 신고번호 DA20-16-0023
- 쿠팡 538043 / itemId 23755269914 — 소낙스 자동차용 워셔액 더 뷰, 2L, 4개
  17,320원 (11% 19,460원 · 100ml당 217원) · 리뷰 22,786 · 로켓배송 · 최대적립 866원 · 로우차트 12-31 기준
"""
from PIL import Image, ImageDraw, ImageFont

F = "work/blog/fonts/"
OUT = "work/threads/1231-post"

W, H = 1080, 1350
M = 92
BG = (247, 244, 239)
INK = (25, 24, 23)
BODY = (70, 66, 60)
MUTED = (110, 104, 95)
SUBTLE = (60, 56, 51)
LINE = (223, 217, 208)
ACCENT = (164, 72, 44)
BOXBG = (238, 233, 225)

CHECK = []


def f(name, size):
    return ImageFont.truetype(F + name, size)


def put(d, xy, s, font, color=INK, tracking=0):
    x, y = xy
    if tracking:
        for ch in s:
            d.text((x, y), ch, font=font, fill=color)
            x += d.textlength(ch, font=font) + tracking
        return
    d.text((x, y), s, font=font, fill=color)


def width(d, s, font):
    return d.textlength(s, font=font)


def card():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    maxw = W - 2 * M

    put(d, (M, 70), "겨울 운전  ·  워셔액", f("Pretendard-Medium.otf", 28), MUTED, tracking=2)

    h1 = "내일 아침 영하 13도"
    h2 = "워셔액부터 바꿔두기"
    put(d, (M, 118), h1, f("Pretendard-SemiBold.otf", 72))
    put(d, (M, 204), h2, f("Pretendard-SemiBold.otf", 72))
    CHECK.append(("headline1", width(d, h1, f("Pretendard-SemiBold.otf", 72)), maxw))
    CHECK.append(("headline2", width(d, h2, f("Pretendard-SemiBold.otf", 72)), maxw))

    d.line([(M, 312), (W - M, 312)], fill=LINE, width=2)

    put(d, (M, 338), "워셔액 체크", f("Pretendard-Medium.otf", 30), MUTED)
    d.text((W - M, 336), "공식 기준", font=f("Pretendard-SemiBold.otf", 30),
           fill=MUTED, anchor="ra")

    rows = [
        ("원액 어는점 기준", "영하 25℃ 이하"),
        ("KS 미인증 조사", "9개 중 5개 미달"),
        ("이미 얼었다면", "레버 반복 금지"),
        ("물 섞으면", "어는점 올라감"),
    ]
    ry = 392
    for label, val in rows:
        lf = f("Pretendard-SemiBold.otf", 40)
        vf = f("Pretendard-SemiBold.otf", 40)
        put(d, (M, ry + 2), label, lf)
        d.text((W - M, ry + 2), val, font=vf, fill=ACCENT if label == "이미 얼었다면" else BODY, anchor="ra")
        CHECK.append((label, width(d, label, lf) + width(d, val, vf) + 40, maxw))
        ry += 76
        d.line([(M, ry - 26), (W - M, ry - 26)], fill=LINE, width=1)

    put(d, (M, ry - 4), "제품을 산다면 ( 소낙스 더 뷰 워셔액 )", f("Pretendard-Medium.otf", 30), MUTED)
    ry += 50

    rows2 = [
        ("소낙스 워셔액 2L × 4개", "17,320원"),
        ("리뷰 22,786 · 로켓배송", "11% 할인"),
    ]
    for label, val in rows2:
        lf = f("Pretendard-SemiBold.otf", 40)
        vf = f("Pretendard-SemiBold.otf", 40)
        put(d, (M, ry + 2), label, lf)
        d.text((W - M, ry + 2), val, font=vf, fill=BODY, anchor="ra")
        CHECK.append((label, width(d, label, lf) + width(d, val, vf) + 40, maxw))
        ry += 74
        d.line([(M, ry - 24), (W - M, ry - 24)], fill=LINE, width=1)

    box_y = ry + 12
    box_h = 284
    d.rectangle([M, box_y, W - M, box_y + box_h], fill=BOXBG)
    put(d, (M + 40, box_y + 20), "살까 말까 3초 정리", f("Pretendard-SemiBold.otf", 30), ACCENT)

    put(d, (M + 40, box_y + 74), "사는 쪽", f("Pretendard-SemiBold.otf", 34), SUBTLE)
    b1 = "아침 영하권에 차 세워두는 집\n원액 어는점 영하 25℃ 이하 에탄올"
    d.text((M + 196, box_y + 72), b1, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)

    put(d, (M + 40, box_y + 184), "감안할 것", f("Pretendard-SemiBold.otf", 34), SUBTLE)
    b2 = "탱크에 남은 여름용·물은 비우고\n물 희석하면 더 빨리 얼어붙음"
    d.text((M + 196, box_y + 182), b2, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)
    for ln in b1.split("\n") + b2.split("\n"):
        CHECK.append((ln, width(d, ln, f("Pretendard-Regular.otf", 34)), 896 - 196))

    fy = box_y + box_h + 20
    src_lines = [
        "출처: 환경부 고시(2026-215호) — 원액 어는점 -25℃ 이하",
        "산업부 기술표준원(2016) — 비KS 워셔액 9개 중 5개 미달",
        "현대차 설명서·한국교통안전공단 — 얼면 분사 반복 금지",
        "쿠팡 12-31 · 정가 19,460원 → 17,320원(11%) · 로켓배송",
    ]
    for i, s in enumerate(src_lines):
        d.text((M, fy + i * 32), s, font=f("Pretendard-Regular.otf", 26), fill=MUTED)
        CHECK.append((f"source{i+1}", width(d, s, f("Pretendard-Regular.otf", 26)), maxw))
    assert fy + 3 * 32 + 30 < H, (fy, fy + 3 * 32 + 30)

    p = f"{OUT}/01-washer-fluid-card.png"
    img.save(p)
    return p, fy, CHECK


if __name__ == "__main__":
    p, fy, checks = card()
    print(p, fy)
    bad = 0
    for name, w, lim in checks:
        flag = "OK" if w <= lim else "OVER"
        if flag == "OVER":
            bad += 1
        print(f"{flag} {w:.0f}/{lim:.0f}  {name}")
    print("OVER", bad)
