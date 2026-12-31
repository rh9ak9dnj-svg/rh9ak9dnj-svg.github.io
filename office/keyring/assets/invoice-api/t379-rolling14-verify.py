#!/usr/bin/env python3
"""T-379 ① RapidAPI 공개 "Test" 배지 14일 캘린더 롤링 예측식 자동 검산 (2026-12-29 · 12-30 · 12-31 갱신).

- 실행 로그(12-03 ~ 12-31, tracker §1-2·§5~§13·§15·§17 실측 46행)와 공개 Test 배지 관측 18점을 대조한다.
- 모형: Test(t) = round_half_up( 성공(t) / 전체(t) * 100 ), 창 = 달력 14일 [t-13 .. t] (그날 관측 시각까지의 실행만).
- 예측식(전일 대비): 분자(t) = 분자(t-1) - 이탈성공(t-14) + 당일성공(t)
                    분모(t) = 분모(t-1) - 이탈전체(t-14) + 당일전체(t)
  → 당일 새 실행(보통 scheduled 1행 Successful) +1 을 분모에 반드시 넣는다(12-28 82%·12-29 정정의 원인).
- 두 방법(① 관측 시각 직접 창 합산 ② 이탈·진입 증분 재귀)으로 각각 계산해 값이 같은지 확인하고,
  관측 18점과 대조해 적중 수를 출력한다.
- 마지막에 01-01 ~ 01-13 궤적표를 "매일 scheduled 1행 Successful" 가정으로 계산한다(미래는 추정). 12-31 실측 2행 모두 Successful(20/24 = 83%)를 기점으로 한다.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import Decimal, ROUND_HALF_UP

D = date

# ── 실행 로그 42행 (날짜, 시각, 트리거, 결과). 12-03~12-08 manual 시각은 기록에 없어 12:00 로 둔다
#    (가장 이른 관측이 12-11 이라 그날들 안의 시각 순서는 어느 관측에도 영향을 주지 않는다).
LOG = [
    # tracker §1-2 (#1~#28)
    ("2026-12-03", "12:00", "manual", True),
    ("2026-12-04", "11:05", "scheduled", True),
    ("2026-12-05", "11:05", "scheduled", True),
    ("2026-12-05", "11:05", "scheduled", True),
    ("2026-12-06", "11:05", "scheduled", True),
    ("2026-12-07", "11:05", "scheduled", True),
    ("2026-12-08", "11:05", "scheduled", True),
    ("2026-12-08", "12:00", "manual", True),
    ("2026-12-08", "12:10", "manual", True),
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
]

# ── 공개 Test 배지 관측 16점 (시각, 배지 %, 출처 절)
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
]


def _dt(d: str, t: str) -> datetime:
    return datetime.strptime(f"{d} {t}", "%Y-%m-%d %H:%M")


EXEC = [( _dt(d, t), ok) for d, t, _trig, ok in LOG]


def pct_half_up(num: int, den: int) -> int:
    return int((Decimal(num * 100) / Decimal(den)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def window_sum(at: datetime) -> tuple[int, int]:
    """① 관측 시각 직접 창 합산: 달력 14일 [at.date()-13 .. at.date()], at 이전 실행만."""
    start = at.date() - timedelta(days=13)
    rows = [ok for ts, ok in EXEC if start <= ts.date() <= at.date() and ts <= at]
    return sum(rows), len(rows)


def recurrence(obs_times: list[datetime]) -> dict[datetime, tuple[int, int]]:
    """② 증분 재귀: 분자 -= 이탈성공(당일-14) + 당일성공, 분모 -= 이탈전체(당일-14) + 당일전체.
    관측 시각 사이에 일어난 이탈(실행일+14일 00:00)과 진입(실행 시각)을 시간 순으로 적용한다."""
    out: dict[datetime, tuple[int, int]] = {}
    first = obs_times[0]
    num, den = window_sum(first)          # 첫 관측만 직접 합산으로 시드
    out[first] = (num, den)
    added = {i for i, (ts, _) in enumerate(EXEC) if ts <= first and ts.date() >= first.date() - timedelta(days=13)}
    prev = first
    for at in obs_times[1:]:
        # 이탈: 실행일+14일 00:00 에 창 밖으로 나간다
        exits = []
        for i, (ts, ok) in enumerate(EXEC):
            if i in added:
                exit_at = datetime.combine(ts.date() + timedelta(days=14), time(0, 0))
                if prev < exit_at <= at:
                    exits.append((exit_at, i, ok))
        # 진입: prev < ts <= at
        enters = [(ts, i, ok) for i, (ts, ok) in enumerate(EXEC) if ts > prev and ts <= at and i not in added]
        events = sorted([(t, "exit", i, ok) for t, i, ok in exits] + [(t, "enter", i, ok) for t, i, ok in enters])
        for _t, kind, i, ok in events:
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

    print("\n== 관측 18점 대조 (모형: 달력 14일 [t-13..t] 롤링 성공률, 반올림 half-up) ==")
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

    # ── 궤적: 12-31 실측(2행 모두 Successful, 20/24 = 83%)에서 매일 scheduled 1행 Successful 가정
    print("\n== 01-01 ~ 01-13 Test 배지 궤적 (가정: 매일 scheduled 1행 Successful) ==")
    state_num, state_den = window_sum(_dt("2026-12-31", "11:22"))
    print(f"기준 12-31 실측: {state_num}/{state_den} = {pct_half_up(state_num, state_den)}%")
    # 일별 집계(지금까지 — 12-30 실제 2행 실패·12-31 2행 성공 포함) + 미래는 성공 1행
    daily = {d: (s, n) for d, (s, n) in by_day.items()}
    cur = D(2027, 1, 1)
    print(f"{'날짜':<6} {'창에서 빠지는 날':<14} {'이탈(성공/전체)':>14} {'당일':>6} {'예측':>10} {'배지':>4}")
    for _ in range(13):
        exit_day = cur - timedelta(days=14)
        es, en = daily.get(exit_day, (0, 0))
        note = ""
        if exit_day == D(2026, 12, 18):
            note = " (11:05 실패 1 + manual 성공 4)"
        elif exit_day == D(2026, 12, 22):
            note = " (scheduled 성공 1·실패 1 + manual 성공 1)"
        elif exit_day == D(2026, 12, 30):
            note = " (scheduled 실패 2 — 마지막 실패 이탈)"
        state_num -= es
        state_den -= en
        add_s, add_n = 1, 1   # 당일 scheduled 1행 Successful 가정
        state_num += add_s
        state_den += add_n
        daily[cur] = (add_s, add_n)   # 가정일을 일별 표에 반영(14일 뒤 이탈 계산용)
        p = pct_half_up(state_num, state_den)
        print(f"{cur.strftime('%m-%d'):<6} {exit_day.strftime('%m-%d'):<14} {f'{es}/{en}':>14} {'+1성공':>6} {f'{state_num}/{state_den}':>10} {p:>3}%{note}")
        cur += timedelta(days=1)

    # ── 01-01 시나리오 (행 수·결과에 따른 배지): 12-18 5행(실패 1 + manual 성공 4) 이탈 → 16/19 에서 시작
    print("\n== 01-01 당일 시나리오 (12-18 5행 이탈 → 16/19 에서 시작) ==")
    base_n, base_d = window_sum(_dt("2026-12-31", "11:22"))
    ex_s, ex_n = by_day[D(2026, 12, 18)]
    b_n, b_d = base_n - ex_s, base_d - ex_n
    for label, s, n in [("1행 성공", 1, 1), ("2행 모두 성공", 2, 2), ("2행 중 1성공 1실패", 1, 2), ("1행 실패", 0, 1), ("2행 모두 실패", 0, 2)]:
        t_n, t_d = b_n + s, b_d + n
        print(f"  {label:<14} {t_n}/{t_d} = {pct_half_up(t_n, t_d)}%")
    return 0 if hits == len(OBS) else 1


if __name__ == "__main__":
    raise SystemExit(main())
