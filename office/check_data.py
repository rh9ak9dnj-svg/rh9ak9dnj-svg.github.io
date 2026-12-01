#!/usr/bin/env python3
"""office/data.json 검사기.

도킹 1·2·3·4 누구나 data.json을 커밋할 때 GitHub Actions가 이 검사를 돌린다.
- JSON 형식과 필수 항목이 맞는지
- 대표님 결재 대기함(pendingApprovals)·오늘의 성과(meta.highlights) 모양이 맞는지
- 공개 페이지에 실명·연락처·이메일 같은 개인정보가 들어가지 않았는지

실행: python3 office/check_data.py
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data.json"

REQUIRED_TOP = [
    "meta", "pendingApprovals", "revenueBoard", "deadlines", "reviewPipeline",
    "links", "members", "securityLog", "securityRules", "reviewRules",
]
REQUIRED_MEMBER = [
    "id", "name", "short", "color", "colorDark", "sprite", "desk", "role",
    "mood", "areas", "connections", "current", "completed", "improve",
]
# 대표님 결재 대기함 한 건에 반드시 있어야 하는 항목
REQUIRED_APPROVAL = ["id", "owner", "title", "detail", "urgency", "copyPrompt"]
URGENCIES = ("긴급", "보통", "낮음")
TONES = ("up", "wait", "neutral")

# 공개 페이지에 있으면 안 되는 것들
FORBIDDEN = [
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "이메일 주소"),
    (re.compile(r"\b01[016789][-.\s]?\d{3,4}[-.\s]?\d{4}\b"), "휴대폰 번호"),
    (re.compile(r"\b\d{6}[-]?[1-4]\d{6}\b"), "주민등록번호 형태"),
    (re.compile(r"rh9ak9dnj|kimdoking|doking50|doking23|doking39|doking46"), "계정 식별자"),
    (re.compile(r"도훈|지혜"), "실명"),
    (re.compile(r"(?i)password\s*[:=]|비밀번호\s*[:=]"), "비밀번호 표기"),
]

# 수익·트랙션 보드 한 채널에 반드시 있어야 하는 항목
REQUIRED_REVENUE = ["id", "name", "owner", "value", "metric", "status", "tone", "gate"]
REVENUE_TONES = ("up", "wait", "zero", "neutral")
# 마감 타임라인 한 건
REQUIRED_DEADLINE = ["date", "dDay", "owner", "title", "detail"]
# 검수 파이프라인 한 건
REQUIRED_PIPELINE = ["id", "title", "author", "reviewer", "status", "statusTone", "updatedAt", "note"]
PIPELINE_TONES = ("ok", "run", "wait")


def parse_day(value):
    """date·dateEnd 문자열을 KST 기준 datetime으로. 실패하면 None."""
    raw = str(value or "").strip()
    if not raw:
        return None
    try:
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone(timedelta(hours=9)))
    return dt


errors: list[str] = []
warnings: list[str] = []


def check_data() -> None:
    try:
        data = json.loads(DATA.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"data.json JSON 문법 오류: {exc}")
        return

    for key in REQUIRED_TOP:
        if key not in data:
            errors.append(f"data.json에 '{key}' 항목이 없습니다")

    members = data.get("members", [])
    if not isinstance(members, list) or len(members) != 4:
        errors.append(f"members 는 4명이어야 합니다 (현재 {len(members) if isinstance(members, list) else '형식 오류'})")

    for m in members if isinstance(members, list) else []:
        mid = m.get("id", "?")
        for key in REQUIRED_MEMBER:
            if key not in m:
                errors.append(f"{mid}: '{key}' 항목이 없습니다")
        desk = m.get("desk") or {}
        if not isinstance(desk, dict) or "x" not in desk or "y" not in desk:
            errors.append(f"{mid}: desk.x / desk.y 가 필요합니다")
        conn = m.get("connections") or {}
        for key in ("github", "google", "naver"):
            if key not in conn:
                warnings.append(f"{mid}: connections.{key} 값이 없습니다 (연동 여부 표시가 비게 됩니다)")

    meta = data.get("meta", {})
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?(\+09:00|Z)?", str(meta.get("updatedAt", ""))):
        warnings.append("meta.updatedAt 은 2026-12-01T10:45:00+09:00 형식으로 적어 주세요")
    if not str(meta.get("updatedBy", "")).strip():
        errors.append("meta.updatedBy 에 data.json을 고친 도킹 이름을 적어 주세요")

    # 상단 ‘오늘의 성과’ 칩
    highlights = meta.get("highlights")
    if not isinstance(highlights, list) or not highlights:
        warnings.append("meta.highlights 가 비어 있습니다 (상단 성과 칩이 표시되지 않습니다)")
    else:
        for i, h in enumerate(highlights):
            if not isinstance(h, dict) or not str(h.get("label", "")).strip() or not str(h.get("value", "")).strip():
                errors.append(f"meta.highlights[{i}]: label 과 value 가 필요합니다")
                continue
            if h.get("tone") and h["tone"] not in TONES:
                warnings.append(f"meta.highlights[{i}]: tone 은 up·wait·neutral 중 하나입니다 (현재 {h['tone']})")

    check_summary_numbers(data, meta, highlights if isinstance(highlights, list) else [])

    # 대표님 결재 대기함
    approvals = data.get("pendingApprovals")
    if not isinstance(approvals, list):
        errors.append("pendingApprovals 는 배열이어야 합니다 (대기 안건이 없으면 빈 배열 [])")
        return
    names = {str(m.get("name", "")) for m in members} if isinstance(members, list) else set()
    seen_ids: set[str] = set()
    for i, a in enumerate(approvals):
        if not isinstance(a, dict):
            errors.append(f"pendingApprovals[{i}]: 객체여야 합니다")
            continue
        aid = str(a.get("id", "?"))
        for key in REQUIRED_APPROVAL:
            if not str(a.get(key, "")).strip():
                errors.append(f"pendingApprovals[{i}]({aid}): '{key}' 값이 비었습니다")
        if a.get("urgency") not in URGENCIES:
            errors.append(f"pendingApprovals[{i}]({aid}): urgency 는 긴급·보통·낮음 중 하나입니다 (현재 {a.get('urgency')!r})")
        if "due" in a and not str(a.get("due", "")).strip():
            warnings.append(f"pendingApprovals[{i}]({aid}): due 가 비었습니다 (urgency 값이 대신 표시됩니다)")
        if aid in seen_ids:
            errors.append(f"pendingApprovals: id '{aid}' 가 중복입니다")
        seen_ids.add(aid)
        if names and str(a.get("owner", "")) not in names:
            warnings.append(f"pendingApprovals[{i}]({aid}): owner '{a.get('owner')}' 가 members 의 이름과 다릅니다 (색 점이 기본색으로 나옴)")

    check_revenue_board(data, names)
    check_deadlines(data, names)
    check_review_pipeline(data, names)


def amounts(text: str) -> list[int]:
    """문자열 안의 숫자를 금액으로 읽는다 (천 단위 쉼표·원·$·+ 는 무시)."""
    return [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", str(text))]


def check_summary_numbers(data: dict, meta: dict, highlights: list) -> None:
    """3초 요약·블로그 편수처럼 두 곳 이상에 적히는 숫자가 서로 맞는지 본다.

    같은 금액·편수를 성과 칩과 revenueBoard·blogCounts 에 나눠 적으면 한쪽만 고쳐
    화면과 문서가 어긋납니다. 어긋나면 배포 전에 이 검사기가 막습니다.
    """
    points = meta.get("todayPoints")
    if points is None:
        warnings.append("meta.todayPoints 가 없습니다 (3초 요약 '오늘 적립'을 성과 칩에서 추정합니다)")
    elif isinstance(points, bool) or not isinstance(points, (int, float)) or points < 0:
        errors.append(f"meta.todayPoints 는 0 이상의 숫자(원)여야 합니다 (현재 {points!r})")
    else:
        want = int(points)
        chip = [h for h in highlights if isinstance(h, dict) and re.search(r"출석|포인트|적립", str(h.get("label", "")))]
        if chip:
            text = str(chip[0].get("value", ""))
            if want not in amounts(text):
                errors.append(f"meta.todayPoints({want})와 성과 칩 '{chip[0].get('label')} {text}' 의 금액이 다릅니다")
        board = data.get("revenueBoard") if isinstance(data.get("revenueBoard"), dict) else {}
        for group in ("domestic", "global"):
            for c in board.get(group) or []:
                if not isinstance(c, dict) or str(c.get("valueNote", "")).strip() != "오늘 적립":
                    continue
                text = str(c.get("value", ""))
                if want not in amounts(text):
                    errors.append(f"meta.todayPoints({want})와 수익 보드 '{c.get('name')}' 값 '{text}' 이 다릅니다")

    bc = meta.get("blogCounts")
    if not isinstance(bc, dict):
        warnings.append("meta.blogCounts 가 없습니다 (블로그 편수 불일치 자동 점검이 꺼집니다)")
        return
    for key in ("published", "public", "neighbor", "drafts"):
        value = bc.get(key)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            errors.append(f"meta.blogCounts.{key} 는 0 이상의 정수여야 합니다 (현재 {value!r})")
    pub, public, neighbor = bc.get("published"), bc.get("public"), bc.get("neighbor")
    if all(isinstance(v, int) and not isinstance(v, bool) for v in (pub, public, neighbor)):
        if pub != public + neighbor:
            errors.append(f"meta.blogCounts: published({pub}) 가 public({public}) + neighbor({neighbor}) 와 다릅니다")
    chip = [h for h in highlights if isinstance(h, dict) and "블로그" in str(h.get("label", ""))]
    drafts = bc.get("drafts")
    if chip and isinstance(pub, int) and isinstance(drafts, int):
        text = str(chip[0].get("value", ""))
        numbers = amounts(text)
        if pub not in numbers or drafts not in numbers:
            errors.append(
                f"meta.highlights 의 블로그 칩 값 '{text}' 이 meta.blogCounts(발행 {pub} · 임시 {drafts})와 다릅니다"
            )


def check_revenue_board(data: dict, names: set[str]) -> None:
    """수익·트랙션 보드: 국내·해외 두 그룹과 채널 한 건의 모양을 검사한다."""
    board = data.get("revenueBoard")
    if not isinstance(board, dict):
        errors.append("revenueBoard 는 객체({domestic:[], global:[]})여야 합니다")
        return
    if not str(board.get("asOf", "")).strip() or parse_day(board.get("asOf")) is None:
        warnings.append("revenueBoard.asOf 는 ISO 시각(2026-12-01T12:04:00+09:00)으로 적어 주세요")
    if not isinstance(board.get("summary"), dict):
        warnings.append("revenueBoard.summary 가 없습니다 (상단 국내·해외 합계 타일이 비게 됩니다)")
    seen: set[str] = set()
    for group in ("domestic", "global"):
        channels = board.get(group)
        if not isinstance(channels, list) or not channels:
            errors.append(f"revenueBoard.{group} 는 채널을 1건 이상 담은 배열이어야 합니다")
            continue
        for i, c in enumerate(channels):
            if not isinstance(c, dict):
                errors.append(f"revenueBoard.{group}[{i}]: 객체여야 합니다")
                continue
            cid = str(c.get("id", "?"))
            for key in REQUIRED_REVENUE:
                if not str(c.get(key, "")).strip():
                    errors.append(f"revenueBoard.{group}[{i}]({cid}): '{key}' 값이 비었습니다")
            if c.get("tone") not in REVENUE_TONES:
                errors.append(f"revenueBoard.{group}[{i}]({cid}): tone 은 up·wait·zero·neutral 중 하나입니다 (현재 {c.get('tone')!r})")
            if names and str(c.get("owner", "")) not in names:
                warnings.append(f"revenueBoard.{group}[{i}]({cid}): owner '{c.get('owner')}' 가 members 의 이름과 다릅니다")
            if not re.search(r"\d", str(c.get("value", ""))):
                warnings.append(f"revenueBoard.{group}[{i}]({cid}): value 에 금액 숫자가 없습니다 (0원·$0 처럼 적어 주세요)")
            if cid in seen:
                errors.append(f"revenueBoard: id '{cid}' 가 중복입니다")
            seen.add(cid)


def check_deadlines(data: dict, names: set[str]) -> None:
    """마감 타임라인: 날짜가 해석되고 D-Day 순으로 정렬돼 있는지 본다."""
    rows = data.get("deadlines")
    if not isinstance(rows, list):
        errors.append("deadlines 는 배열이어야 합니다 (마감이 없으면 빈 배열 [])")
        return
    prev = None
    for i, d in enumerate(rows):
        if not isinstance(d, dict):
            errors.append(f"deadlines[{i}]: 객체여야 합니다")
            continue
        title = str(d.get("title", f"deadlines[{i}]"))
        for key in REQUIRED_DEADLINE:
            if not str(d.get(key, "")).strip():
                errors.append(f"deadlines[{i}]({title}): '{key}' 값이 비었습니다")
        start = parse_day(d.get("date"))
        if start is None:
            errors.append(f"deadlines[{i}]({title}): date 를 2026-12-02 또는 2026-12-02T17:00:00+09:00 형식으로 적어 주세요")
        end = parse_day(d.get("dateEnd"))
        if d.get("dateEnd") and end is None:
            errors.append(f"deadlines[{i}]({title}): dateEnd 형식이 잘못됢습니다")
        if start and end and end < start:
            errors.append(f"deadlines[{i}]({title}): dateEnd 가 date 보다 빠릅니다")
        if not isinstance(d.get("urgent"), bool):
            errors.append(f"deadlines[{i}]({title}): urgent 는 true·false 여야 합니다")
        if names and str(d.get("owner", "")) not in names:
            warnings.append(f"deadlines[{i}]({title}): owner '{d.get('owner')}' 가 members 의 이름과 다릅니다")
        if start:
            if prev and start < prev:
                warnings.append(f"deadlines[{i}]({title}): D-Day 순이 아닙니다 (화면은 자동 정렬하지만 data.json도 맞춰 주세요)")
            prev = start


def check_review_pipeline(data: dict, names: set[str]) -> None:
    """검수 파이프라인: 담당·검수자·상태·시각을 검사한다."""
    rows = data.get("reviewPipeline")
    if not isinstance(rows, list):
        errors.append("reviewPipeline 는 배열이어야 합니다 (진행 중인 검수가 없으면 빈 배열 [])")
        return
    seen: set[str] = set()
    for i, r in enumerate(rows):
        if not isinstance(r, dict):
            errors.append(f"reviewPipeline[{i}]: 객체여야 합니다")
            continue
        rid = str(r.get("id", "?"))
        for key in REQUIRED_PIPELINE:
            if not str(r.get(key, "")).strip():
                errors.append(f"reviewPipeline[{i}]({rid}): '{key}' 값이 비었습니다")
        if r.get("statusTone") not in PIPELINE_TONES:
            errors.append(f"reviewPipeline[{i}]({rid}): statusTone 은 ok·run·wait 중 하나입니다 (현재 {r.get('statusTone')!r})")
        if parse_day(r.get("updatedAt")) is None:
            errors.append(f"reviewPipeline[{i}]({rid}): updatedAt 은 ISO 시각으로 적어 주세요")
        if names and str(r.get("author", "")) not in names:
            warnings.append(f"reviewPipeline[{i}]({rid}): author '{r.get('author')}' 가 members 의 이름과 다릅니다")
        if names and not any(n in str(r.get("reviewer", "")) for n in names):
            warnings.append(f"reviewPipeline[{i}]({rid}): reviewer 에 도킹 이름이 없습니다")
        if rid in seen:
            errors.append(f"reviewPipeline: id '{rid}' 가 중복입니다")
        seen.add(rid)



def check_secrets() -> None:
    for path in sorted(ROOT.glob("*")):
        if path.suffix.lower() not in {".html", ".json", ".md", ".js", ".css"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern, label in FORBIDDEN:
            for hit in pattern.finditer(text):
                line = text[: hit.start()].count("\n") + 1
                errors.append(f"{path.name}:{line} 에 {label}로 보이는 문자열이 있습니다 → '{hit.group(0)}'")


def main() -> int:
    check_data()
    check_secrets()
    for w in warnings:
        print(f"경고: {w}")
    if errors:
        print("\n검사 실패:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("office 검사 통과: data.json 형식 정상, 개인정보 패턴 0건")
    return 0


if __name__ == "__main__":
    sys.exit(main())
