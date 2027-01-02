#!/usr/bin/env python3
"""T-379 ① RapidAPI 공개 "Test" 배지 14일 롤링 예측식 자동 검산 (2027-01-02 갱신).

- 실행 로그(12-03 ~ 01-02, tracker §1-2·§5~§13·§15·§17·§18·§19 실측 49행)와 공개 Test 배지 관측 20점을 대조한다.
- 모형: Test(t) = round_half_up( 성공(t) / 전체(t) * 100 ), 창 = **지금부터 14일(336시간) 롤링** [t-14일 .. t].
    * 12-29~12-31 에 쓰던 "달력 14일 [t-13 .. t]" 모형은 관측 18점을 맞혔지만 01-01 에 빗나갔다:
      달력 모형 예상 86%(18/21) vs 실측 88%. 실측 88% 는 22/25 = 지금(01-01 11:50) 기준 336시간 창 —
      12-18 11:05 실패는 이미 빠졌고(11:05+14일=01-01 11:05) 12-18 11:51~12:35 manual 성공 4건은
      아직 안에 있다. 그래서 창은 달력 날짜가 아니라 실행 시각 기준 336시간으로 확정한다 [관측 19점 적중].
    * 12-08 manual 2건(#8·#9)은 시각이 기록에 없다. 12-08 11:11~11:16 KST Render 전환 작업 중에
      실행된 것으로 보고 11:15 로 둔다(슬라이딩 모형에서 12-22 11:58 관측이 35% 가 되려면 두 건이
      11:58 이전이어야 한다 — 달력 모형에서는 시각이 무관했다).
- 두 방법(① 관측 시각 직접 창 합산 ② 이탈·진입 증분 재귀)으로 각각 계산해 값이 같은지 확인하고,
  관측 20점과 대조해 적중 수를 출력한다. 참고로 달력 14일 모형 값도 함께 출력한다(01-01 에서 빗나감).
- 마지막에 01-02 실측(18/21 = 86%)에서 01-03 ~ 01-14 궤적표를 "매일 scheduled 1행 Successful · 11:20 관측"
  가정으로 계산한다(미래는 추정). 100% 도달일을 출력한다.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import Decimal, ROUND_HALF_UP

D = date
WINDOW = timedelta(days=14)   # 336시간 슬라이딩 창 (01-01 실측으로 확정)

# ── 실행 로그 48행 (날짜, 시각, 트리거, 결과)
#    12-03~12-08 manual 시각은 기록에 없다. 12-08 manual 2건은 Render 전환(11:11~11:16) 중 실행으로 보고 11:15 [추정].
LOG = [
    # tracker §1-2 (#1~#28)
    ("2026-12-03", "12:00", "manual", True),
    ("2026-12-04", "11:05", "scheduled", True),
    ("2026-12-05", "11:05", "scheduled", True),
    ("2026-12-05", "11:05", "scheduled", True),
    ("2026-12-06", "11:05", "scheduled", True),
    ("2026-12-07", "11:05", "scheduled", True),
    ("2026-12-08", "11:05", "scheduled", True),
    ("2026-12-08", "11:15", "manual", True),   # #8 880 ms — 시각 미기록 [추정 11:15]
    ("2026-12-08", "11:15", "manual", True),   # #9 770 ms — 시각 미기록 [추정 11:15]
    ("2026-12-09", "11:05", "scheduled", False),
    ("2026-12-10", "11:05", "scheduled", False),
    ("2026-12-10", "11:05", "scheduled", False),
    ("2026-12-11", "11:05", "scheduled", False),
    ("2026-12-11", "11:05", "scheduled", False),
    ("2026-12-12", "11:05", "scheduled", False),
    ("2026-12-13", "11:05", "scheduled", False),
    ("2026-12-13", "11:05", "scheduled", False),
    ("2026-12-14", "11:05", "scheduled", False),
    ("2026-12-15", "11:05", "scheduled", False),
    ("2026-12-16", "11:05", "scheduled", False),
    ("2026-12-17", "11:05", "scheduled", False),
    ("2026-12-17", "11:05", "scheduled", False),
    ("2026-12-18", "11:05", "scheduled", False),
    ("2026-12-18", "11:51", "manual", True),
    ("2026-12-18", "11:54", "manual", True),
    ("2026-12-18", "12:14", "manual", True),
    ("2026-12-18", "12:35", "manual", True),
    ("2026-12-19", "11:05", "scheduled", True),
    # §5~§13 (#29~#42)
    ("2026-12-20", "11:05", "scheduled", True),
    ("2026-12-21", "11:05", "scheduled", True),
    ("2026-12-22", "11:05", "scheduled", True),   # #1 15,277 ms
    ("2026-12-22", "11:05", "scheduled", False),  # #2 716 ms 502
    ("2026-12-22", "12:11", "manual", True),      # 24,049 ms
    ("2026-12-23", "11:05", "scheduled", True),
    ("2026-12-24", "11:05", "scheduled", True),
    ("2026-12-24", "11:05", "scheduled", True),
    ("2026-12-25", "11:05", "scheduled", True),
    ("2026-12-25", "11:05", "scheduled", True),
    ("2026-12-26", "11:05", "scheduled", True),
    ("2026-12-27", "11:05", "scheduled", True),
    ("2026-12-28", "11:05", "scheduled", True),
    ("2026-12-29", "11:05", "scheduled", True),
    # §15 (#43~#44) — 12-30 11:05 scheduled 2행 모두 Failed(502 no-deploy)
    ("2026-12-30", "11:05", "scheduled", False),
    ("2026-12-30", "11:05", "scheduled", False),
    # §17 (#45~#46) — 12-31 11:05 scheduled 2행 모두 Successful(1차 502 no-deploy → 2차 200)
    ("2026-12-31", "11:05", "scheduled", True),
    ("2026-12-31", "11:05", "scheduled", True),
    # §18 (#47~#48) — 01-01 11:05 scheduled 2행 모두 Successful(1차 502 no-deploy → 2차 200)
    ("2027-01-01", "11:05", "scheduled", True),
    ("2027-01-01", "11:05", "scheduled", True),
    # §19 (#49) — 01-02 11:05 scheduled 1행 Successful(1차 502 no-deploy 587 ms → 2차 200 13,540 ms, 14,129 ms)
    #   3일 연속 2행 중복이 끝나고 1행으로 돌아옴(최근 12일 중 2행 6일 / 1행 6일)
    ("2027-01-02", "11:05", "scheduled", True),
]

# ── 공개 Test 배지 관측 19점 (날짜, 시각, 배지 %, 출처 절)
OBS = [
    ("2026-12-11", "12:00", 64, "tracker §1-3"),
    ("2026-12-13", "12:00", 53, "tracker §1-3"),
    ("2026-12-16", "12:00", 45, "tracker §1-3"),
    ("2026-12-18", "12:04", 39, "트래커 §1-3 (12-18 증거 문서 46행)"),
    ("2026-12-18", "14:16", 44, "트래커 §1-3 (12-18 증거 문서 46행)"),
    ("2026-12-19", "11:17", 42, "§1-3 / 12-19 캡처"),
    ("2026-12-20", "11:18", 42, "§5-3"),
    ("2026-12-22", "11:58", 35, "§6-2"),
    ("2026-12-22", "12:12", 38, "§6-2"),
    ("2026-12-23", "12:15", 42, "§7-2"),
    ("2026-12-24", "11:23", 50, "§8-2"),
    ("2026-12-25", "11:22", 58, "§9-2"),
    ("2026-12-26", "11:20", 63, "§10-2"),
    ("2026-12-27", "12:45", 70, "§11-2"),
    ("2026-12-28", "11:50", 74, "§12-2"),
    ("2026-12-29", "11:19", 78, "§13-2"),
    ("2026-12-30", "11:25", 75, "§15-2"),
    ("2026-12-31", "11:22", 83, "§17-2"),
    ("2027-01-01", "11:50", 88, "§18-2 (2행 모두 성공 = 22/25)"),
    ("2027-01-02", "11:20", 86, "§19-2 (1행 성공 = 18/21)"),
]


def _dt(d: str, t: str) -> datetime:
    return datetime.strptime(f"{d} {t}", "%Y-%m-%d %H:%M")


EXEC = [( _dt(d, t), ok) for d, t, _trig, ok in LOG]


def pct_half_up(num: int, den: int) -> int:
    return int((Decimal(num * 100) / Decimal(den)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def window_sum(at: datetime, window: timedelta = WINDOW) -> tuple[int, int]:
    """① 관측 시각 직접 창 합산: [at - 14일 .. at] — 실행 시각 기준 슬라이딩."""
    start = at - window
    rows = [ok for ts, ok in EXEC if start <= ts <= at]
    return sum(rows), len(rows)


def calendar_window_sum(at: datetime) -> tuple[int, int]:
    """참고용 옛 모형: 달력 14일 [t-13 .. t] (01-01 에서 빗나감)."""
    start = at.date() - timedelta(days=13)
    rows = [ok for ts, ok in EXEC if start <= ts.date() <= at.date() and ts <= at]
    return sum(rows), len(rows)


def recurrence(obs_times: list[datetime]) -> dict[datetime, tuple[int, int]]:
    """② 증분 재귀: 실행은 ts + 14일 에 창을 떠나고, 실행 시각 ts 에 들어온다."""
    out: dict[datetime, tuple[int, int]] = {}
    first = obs_times[0]
    num, den = window_sum(first)
    out[first] = (num, den)
    added = {i for i, (ts, _) in enumerate(EXEC) if first - WINDOW <= ts <= first}
    prev = first
    for at in obs_times[1:]:
        exits = []
        for i, (ts, ok) in enumerate(EXEC):
            if i in added and prev < ts + WINDOW <= at:
                exits.append((ts + WINDOW, "exit", i, ok))
        enters = [(ts, "enter", i, ok) for i, (ts, ok) in enumerate(EXEC) if prev < ts <= at and i not in added]
        for _t, kind, i, ok in sorted(exits + enters):
            if kind == "exit":
                num -= int(ok)
                den -= 1
                added.discard(i)
            else:
                num += int(ok)
                den += 1
                added.add(i)
        out[at] = (num, den)
        prev = at
    return out


def main() -> int:
    print("== 실행 로그 ==")
    print(f"총 {len(LOG)}행 · 성공 {sum(1 for _, ok in EXEC if ok)} · 실패 {sum(1 for _, ok in EXEC if not ok)}")
    by_day = defaultdict(lambda: [0, 0])
    for ts, ok in EXEC:
        by_day[ts.date()][0] += int(ok)
        by_day[ts.date()][1] += 1
    print("일별(성공/전체):", " · ".join(f"{d.strftime('%m-%d')} {s}/{n}" for d, (s, n) in sorted(by_day.items())))

    obs_times = [_dt(d, t) for d, t, _p, _s in OBS]
    rec = recurrence(obs_times)

    print("\n== 관측 20점 대조 (모형: 336시간 슬라이딩 창 [t-14일..t], 반올림 half-up) ==")
    print(f"{'#':>2}  {'관측 시각':<16} {'①직접':>8} {'②재귀':>8} {'예측%':>5} {'실측%':>5}  판정")
    hits = 0
    for i, ((d, t, p, src), at) in enumerate(zip(OBS, obs_times), 1):
        n1, d1 = window_sum(at)
        n2, d2 = rec[at]
        p1, p2 = pct_half_up(n1, d1), pct_half_up(n2, d2)
        assert (n1, d1) == (n2, d2), f"직접·재귀 불일치 at {at}: {(n1, d1)} vs {(n2, d2)}"
        ok = p1 == p
        hits += ok
        print(f"{i:>2}  {d} {t:<5} {f'{n1}/{d1}':>8} {f'{n2}/{d2}':>8} {p1:>5} {p:>5}  {'적중' if ok else '불일치'}  ({src})")
    print(f"\n적중: {hits}/{len(OBS)} · 두 방법(직접 창 합산 = 증분 재귀) 전 지점 일치")

    # 참고: 옛 달력 14일 모형은 01-01 에서 빗나간다.
    cal_hits, cal_last = 0, None
    for d, t, p, _s in OBS:
        n, den = calendar_window_sum(_dt(d, t))
        cal_hits += pct_half_up(n, den) == p
        cal_last = (d, pct_half_up(n, den), p, n, den)
    print(f"참고 — 달력 14일 [t-13..t] 모형: {cal_hits}/{len(OBS)} 적중 · 마지막(01-01) 예측 {cal_last[1]}%({cal_last[3]}/{cal_last[4]}) vs 실측 {cal_last[2]}%")

    # ── 궤적: 01-02 11:20 실측(18/21 = 86%)에서 매일 scheduled 1행 Successful · 11:20 관측 가정
    print("\n== 01-03 ~ 01-14 Test 배지 궤적 (가정: 매일 scheduled 1행 Successful · 11:20 KST 관측) ==")
    sim = list(EXEC)
    cur = D(2027, 1, 2)
    print(f"기준 01-02 11:20 실측: {window_sum(_dt('2027-01-02', '11:20'))[0]}/{window_sum(_dt('2027-01-02', '11:20'))[1]} = "
          f"{pct_half_up(*window_sum(_dt('2027-01-02', '11:20')))}%")
    hundred = None
    for _ in range(12):
        cur = cur + timedelta(days=1)
        sim.append((_dt(cur.isoformat(), "11:05"), True))     # 당일 scheduled 1행 성공 가정
        at = _dt(cur.isoformat(), "11:20")
        start = at - WINDOW
        rows = [ok for ts, ok in sim if start <= ts <= at]
        n, den = sum(rows), len(rows)
        p = pct_half_up(n, den)
        if hundred is None and p == 100:
            hundred = cur
        print(f"{cur.strftime('%m-%d'):<6} 창 {start.strftime('%m-%d %H:%M')} ~ {at.strftime('%m-%d %H:%M')}  {n}/{den}  {p:>3}%")
    print(f"\n100% 도달일: {hundred} [추정 — 매일 scheduled 1행 Successful 가정]")

    # ── 01-03 당일 시나리오 (01-02 실측 18/21 에서 12-20 11:05 행이 창을 떠난 뒤)
    print("\n== 01-03 당일 시나리오 (01-02 11:20 실측 18/21 에서 출발, 01-03 11:20 관측) ==")
    at = _dt("2027-01-03", "11:20")
    base = [(ts, ok) for ts, ok in EXEC if at - WINDOW <= ts <= at]
    b_n, b_d = sum(ok for _, ok in base), len(base)
    print(f"  (창 이탈 후·당일 실행 전: {b_n}/{b_d} = {pct_half_up(b_n, b_d)}%)")
    for label, s, n in [("1행 성공", 1, 1), ("2행 모두 성공", 2, 2), ("2행 중 1성공 1실패", 1, 2), ("1행 실패", 0, 1), ("2행 모두 실패", 0, 2)]:
        t_n, t_d = b_n + s, b_d + n
        print(f"  {label:<14} {t_n}/{t_d} = {pct_half_up(t_n, t_d)}%")
    return 0 if hits == len(OBS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
