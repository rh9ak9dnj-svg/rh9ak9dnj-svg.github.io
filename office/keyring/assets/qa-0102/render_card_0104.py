#!/usr/bin/env python3
"""@doking.note 01-04(월) 15:00 발행 후보 — 눈 예보·영하 7도 차 앞유리 성에 4:5 카드 (1080x1350).

카드 가독성 최소 규격(§6): 헤드라인 >=72 · 본문 행·값 >=40 · 박스 본문 >=34 · 섹션 라벨 >=28 · 출처 >=26
01-04 카드 개선(전 → 후, 0101 카드 대비):
  - 출처 4줄 26px(375px 환산 9.0px) → 3줄 30px(10.4px). 375px에서 10px 아래로 떨어지던 최하위 텍스트를 규격 위로 올림.
  - 헤드라인에 그날 예보 수치(-7도·눈)를 그대로, 제품 가격·리뷰는 '제품을 산다면' 표에 유지.
01-02 T-408 반영(19h 보류·1회 반복): 변수 1개 = 첫 줄 후킹을 더 구체적 상황 문구로 — 본문 첫 줄·카드 헤드라인을 같은 문구로 동기화(h1 '월요일 아침 영하 7도' + h2 '뜨거운 물 부으면 유리 갈라짐').
근거:
- nimin 자동차 성에제거제 차량용 뿌리는 성에제거 스프레이 앞유리 김서림방지제 습기 눈제거제, 1개, 500ml
  쿠팡 9745204757 / itemId 29173703914 — 로우차트 1/2: 9,900원(9%·정가 10,900원·100ml당 1,980원·역대최저·로켓배송·리뷰 310·최대적립 495원)
- 사용 순서: 시동·제습 → 유리 위에서 아래로 분사 → 30초~1분 대기 → 부드럽게 밀어내기 (sano.co.kr 2026-12-06)
- 뜨거운 물 금지(열충격 유리 파손)·와이퍼는 얼음이 다 녹은 뒤 (한국교통안전공단 안내 인용 sano, MBC 스마트리빙 2021-01-12)
"""
from PIL import Image, ImageDraw, ImageFont

F = "work/blog/fonts/"
OUT = "work/threads/0104-post"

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

    put(d, (M, 70), "겨울 아침  ·  차 앞유리 성에", f("Pretendard-Medium.otf", 28), MUTED, tracking=2)

    h1 = "월요일 아침 영하 7도"
    h2 = "뜨거운 물 부으면 유리 갈라짐"
    put(d, (M, 118), h1, f("Pretendard-SemiBold.otf", 72))
    put(d, (M, 204), h2, f("Pretendard-SemiBold.otf", 72))
    CHECK.append(("headline1", width(d, h1, f("Pretendard-SemiBold.otf", 72)), maxw))
    CHECK.append(("headline2", width(d, h2, f("Pretendard-SemiBold.otf", 72)), maxw))

    d.line([(M, 312), (W - M, 312)], fill=LINE, width=2)

    put(d, (M, 338), "성에 체크", f("Pretendard-Medium.otf", 30), MUTED)
    d.text((W - M, 336), "제품·안내 기준", font=f("Pretendard-SemiBold.otf", 30),
           fill=MUTED, anchor="ra")

    rows = [
        ("뜨거운 물", "유리 손상 위험"),
        ("성에제거제", "위에서 아래로 분사"),
        ("대기 시간", "30초~1분"),
        ("와이퍼", "다 녹은 뒤 작동"),
    ]
    ry = 392
    for label, val in rows:
        lf = f("Pretendard-SemiBold.otf", 40)
        vf = f("Pretendard-SemiBold.otf", 40)
        put(d, (M, ry + 2), label, lf)
        d.text((W - M, ry + 2), val, font=vf, fill=ACCENT if label == "뜨거운 물" else BODY, anchor="ra")
        CHECK.append((label, width(d, label, lf) + width(d, val, vf) + 40, maxw))
        ry += 76
        d.line([(M, ry - 26), (W - M, ry - 26)], fill=LINE, width=1)

    put(d, (M, ry - 4), "제품을 산다면 ( nimin 성에제거제 )", f("Pretendard-Medium.otf", 30), MUTED)
    ry += 50

    rows2 = [
        ("nimin 성에제거제 500ml", "9,900원"),
        ("리뷰 310 · 로켓배송", "100ml당 1,980원"),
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
    b1 = "아침마다 성에 긁느라 5분 아까운 차\n알코올 성분이라 얼음 녹는 속도 빠름"
    d.text((M + 196, box_y + 72), b1, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)

    put(d, (M + 40, box_y + 184), "감안할 것", f("Pretendard-SemiBold.otf", 34), SUBTLE)
    b2 = "뿌리고 30초~1분 기다려야 함\n안쪽 김서림은 에어컨·외기로 따로"
    d.text((M + 196, box_y + 182), b2, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)
    for ln in b1.split("\n") + b2.split("\n"):
        CHECK.append((ln, width(d, ln, f("Pretendard-Regular.otf", 34)), 896 - 196))

    fy = box_y + box_h + 20
    SRC = 30   # 0101 카드 26 → 30 (375px 환산 9.0 → 10.4px)
    src_lines = [
        "출처: 로우차트 1/2 · 9,900원(9%·정가 10,900) · 리뷰 310 · 로켓배송",
        "사용법 sano 안내 — 시동·제습 → 위→아래 분사 → 30초~1분 뒤 밀어내기",
        "뜨거운 물·얼은 와이퍼 금지 — 교통안전공단·MBC 스마트리빙 안내",
    ]
    for i, s in enumerate(src_lines):
        d.text((M, fy + i * 36), s, font=f("Pretendard-Regular.otf", SRC), fill=MUTED)
        CHECK.append((f"source{i+1}", width(d, s, f("Pretendard-Regular.otf", SRC)), maxw))
    assert fy + 2 * 36 + 34 < H, (fy, fy + 2 * 36 + 34)

    p = f"{OUT}/01-windshield-frost-card.png"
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
