#!/usr/bin/env python3
"""@doking.note 12-28 무링크 일반 글 — 욕실 배수구 냄새·머리카락 거름망 4:5 카드 (1080x1350).

카드 가독성 최소 규격(§6, 12-21 신설):
헤드라인 >=72 · 본문 행·값 >=40 · 박스 본문 >=34 · 섹션 라벨 >=28 · 출처 >=26
보조 회색 (110,104,95) on (247,244,239) = 5.03:1

근거:
- 국토교통부 「건축물의 설비기준 등에 관한 규칙」 별표 6 (2.1.7 배수트랩 (1) 봉수깊이는 50~100 mm)
- 도쿄도 하수도국 「욕실이나 세면기에 쌓인 머리카락, 그대로 흘려보내도 괜찮나요?」 (2025)
- 한국배관협회 「배수구 냄새, 청소해도 남는다면 트랩을 확인하세요」 (2022-12-22)
- 쿠팡 166154300 / itemId 476100278 — MEO 욕실 머리카락 배수구 거름망 20p, 1개
  3,810원(단일 표기 · 로우차트 25% 5,100→3,810, 타이밍 24% 5,015→3,810 으로 정가가 달라 단일가로 통일)
  리뷰 1,457 · 로켓배송 · 최대적립 190원 · 약 15×15cm 스티커형(부직포) 20개입
"""
from PIL import Image, ImageDraw, ImageFont

F = "work/blog/fonts/"
OUT = "work/threads/1228-post"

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

    # 상단 라벨 (>=28)
    put(d, (M, 70), "겨울 살림  ·  욕실 배수구", f("Pretendard-Medium.otf", 28), MUTED, tracking=2)

    # 헤드라인 (>=72)
    h1 = "욕실 배수구 냄새,"
    h2 = "트랩부터 확인"
    put(d, (M, 118), h1, f("Pretendard-SemiBold.otf", 72))
    put(d, (M, 204), h2, f("Pretendard-SemiBold.otf", 72))
    CHECK.append(("headline1", width(d, h1, f("Pretendard-SemiBold.otf", 72)), maxw))
    CHECK.append(("headline2", width(d, h2, f("Pretendard-SemiBold.otf", 72)), maxw))

    d.line([(M, 312), (W - M, 312)], fill=LINE, width=2)

    # 섹션 1 — 냄새 날 때 점검 순서 4줄
    put(d, (M, 338), "냄새 날 때 점검 순서", f("Pretendard-Medium.otf", 30), MUTED)
    d.text((W - M, 336), "공식 기준", font=f("Pretendard-SemiBold.otf", 30),
           fill=MUTED, anchor="ra")

    rows = [
        ("냄새 위치", "바닥·세면대"),
        ("트랩 물", "봉수 50~100mm"),
        ("거름망", "머리카락 제거"),
        ("그래도 남으면", "관리사무소·점검"),
    ]
    ry = 392
    for label, val, in [(r[0], r[1]) for r in rows]:
        lf = f("Pretendard-SemiBold.otf", 40)
        vf = f("Pretendard-SemiBold.otf", 40)
        put(d, (M, ry + 2), label, lf)
        d.text((W - M, ry + 2), val, font=vf, fill=ACCENT if label == "트랩 물" else BODY, anchor="ra")
        CHECK.append((label, width(d, label, lf) + width(d, val, vf) + 40, maxw))
        ry += 78
        d.line([(M, ry - 26), (W - M, ry - 26)], fill=LINE, width=1)

    # 섹션 2 — 제품
    put(d, (M, ry - 4), "제품을 산다면 ( 붙이는 거름망 )", f("Pretendard-Medium.otf", 30), MUTED)
    ry += 50

    rows2 = [
        ("붙이는 거름망 20매", "3,810원"),
        ("리뷰 1,457 · 로켓배송", "약 15×15cm"),
    ]
    for label, val in rows2:
        lf = f("Pretendard-SemiBold.otf", 40)
        vf = f("Pretendard-SemiBold.otf", 40)
        put(d, (M, ry + 2), label, lf)
        d.text((W - M, ry + 2), val, font=vf, fill=BODY, anchor="ra")
        CHECK.append((label, width(d, label, lf) + width(d, val, vf) + 40, maxw))
        ry += 76
        d.line([(M, ry - 24), (W - M, ry - 24)], fill=LINE, width=1)

    # 박스: 살까 말까 3초 정리 (항목 2개 × 각 2줄, >=34)
    box_y = ry + 12
    box_h = 290
    d.rectangle([M, box_y, W - M, box_y + box_h], fill=BOXBG)
    put(d, (M + 40, box_y + 20), "살까 말까 3초 정리", f("Pretendard-SemiBold.otf", 30), ACCENT)

    put(d, (M + 40, box_y + 74), "사는 쪽", f("Pretendard-SemiBold.otf", 34), SUBTLE)
    b1 = "샤워 후 거름망 비우기 번거로운 집\n붙였다 떼는 스티커형 · 1매 190원꼴"
    d.text((M + 196, box_y + 72), b1, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)

    put(d, (M + 40, box_y + 184), "감안할 것", f("Pretendard-SemiBold.otf", 34), SUBTLE)
    b2 = "젖은 바닥에는 잘 안 붙음\n울퉁불퉁한 배수구는 들뜰 수 있음"
    d.text((M + 196, box_y + 182), b2, font=f("Pretendard-Regular.otf", 34), fill=SUBTLE, spacing=14)
    for ln in b1.split("\n") + b2.split("\n"):
        CHECK.append((ln, width(d, ln, f("Pretendard-Regular.otf", 34)), 896 - 196))

    fy = box_y + box_h + 20
    src_lines = [
        "출처: 국토교통부 건축물설비기준규칙 별표 6(봉수 50~100mm)",
        "도쿄도 하수도국 「욕실·세면기 머리카락」 안내(2025) · 한국배관협회(2022)",
        "쿠팡 12-27 기준 · 리뷰 1,457 · 로켓배송 · MEO 거름망 20p 3,810원",
    ]
    for i, s in enumerate(src_lines):
        d.text((M, fy + i * 32), s, font=f("Pretendard-Regular.otf", 26), fill=MUTED)
        CHECK.append((f"source{i+1}", width(d, s, f("Pretendard-Regular.otf", 26)), maxw))
    assert fy + 2 * 32 + 30 < H, (fy, fy + 2 * 32 + 30)

    p = f"{OUT}/01-bathroom-drain-card.png"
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
