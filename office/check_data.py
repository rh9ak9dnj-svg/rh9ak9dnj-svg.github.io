#!/usr/bin/env python3
"""office/ 자료 검사기.

도킹 1·2·3·4 4명이 커밋할 때 이 검사를 돌린다.
- data.json(사무실 1 · 피클 본부)과 keyring-data.json(사무실 2 · 12-14 정리 뒤 기록물)의
  JSON 형식과 필수 항목이 맞는지
- 대표님 결재 대기함(pendingApprovals)·오늘의 성과(meta.highlights) 모양이 맞는지
- 공개 페이지에 실명·연락처·이메일 같은 개인정보가 들어가지 않았는지
  (office/ 아래 .html·.json·.md·.js·.css 전체 — keyring/ 하위 문서 포함)

실행: python3 office/check_data.py
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data.json"
KEYRING = ROOT / "keyring-data.json"
TARGETS = (DATA, KEYRING)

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
DEFAULT_CONNECTION_KEYS = ["github", "google", "naver"]
# 업무 상태(members[].current[].kind) — 없으면 active 로 본다(기존 자료 호환)
TASK_KINDS = ("active", "routine", "waiting", "done")

# 사무실 2(키링 하위부서)는 2026-12-14 대표님 결정으로 키링1~4·브이1~2 6명을 정리했다.
# 그 파일은 이제 '12-14 이전 기록'이고 현행 인원은 0명이다(members 빈 배열).
# meta.archived 가 true 인 기록물 파일은 멤버 수·빈 수익 보드를 봐주고, 구조·개인정보 검사는 그대로 한다.
ARCHIVE_FLAG = "archived"
# 사무실별 인원 (data.json 4명· keyring-data.json 0명=정리됨)
EXPECTED_MEMBERS = {DATA: 4, KEYRING: 0}

# 공개 페이지에 있으면 안 되는 것들
FORBIDDEN = [
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "이메일 주소"),
    (re.compile(r"\b01[016789][-.\s]?\d{3,4}[-.\s]?\d{4}\b"), "휴대폰 번호"),
    (re.compile(r"\b\d{6}[-]?[1-4]\d{6}\b"), "주민등록번호 형태"),
    (re.compile(r"rh9ak9dnj|kimdoking|doking50|doking23|doking39|doking46"), "계정 식별자"),
# ↑ 계정 식별자 검사는 '맨 문자열'을 잡는다. 아래 SELF_URL_RE 안의 것은 예외다 —
#   저장소 자기 주소(공개 저장소 github.com/{owner}/…, {owner}.github.io/…)에 들어가는 계정 이름은
#   이미 공개돼 있고, evidence 에 출처 주소를 남기는 것이 규칙이기도 하다(12-11 18:30 검수).
#   개인 메일·휴대폰·실명은 그대로 실패다 — 이 예외는 주소 안의 계정 이름에만 적용된다.
    (re.compile(r"도훈|지혜"), "실명"),
# 12-17 (A-95 재발): 실명이 URL 슬러그에 퍼센트 인코딩으로 들어가면 위 '실명' 검사를 빠져나간다.
#   rapidapi.com/%EA%B9%80%EB%8F%84%ED%9B%88/api/... 처럼 공개 페이지 주소가 실명을 담는 경우가 있었다.
#   인코딩된 형태도 같은 값이므로 저장소 증거에는 쓰지 않는다(호스트·경로만 남기고 슬러그는 지운다).
    (re.compile(r"%EA%B9%80%EB%8F%84%ED%9B%88|%EB%8F%84%ED%9B%88|%EC%A7%80%ED%98%9C", re.I), "실명(퍼센트 인코딩)"),
    (re.compile(r"(?i)password\s*[:=]|비밀번호\s*[:=]"), "비밀번호 표기"),
]

# 수익·트랙션 보드 한 채널에 반드시 있어야 하는 항목
REQUIRED_REVENUE = ["id", "name", "owner", "state", "value", "exposure", "metric", "status", "tone", "gate"]
REVENUE_TONES = ("up", "wait", "zero", "neutral")
# 12-02 총회의 확정 — 채널마다 접음·유지·신규 3색 상태를 적는다
REVENUE_STATES = ("접음", "유지", "신규")
# 마감 타임라인 한 건
REQUIRED_DEADLINE = ["date", "dDay", "owner", "title", "detail"]
# 검수 파이프라인 한 건
REQUIRED_PIPELINE = ["id", "title", "author", "reviewer", "status", "statusTone", "updatedAt", "note"]
PIPELINE_TONES = ("ok", "run", "wait")

TEXT_SUFFIXES = {".html", ".json", ".md", ".js", ".css", ".txt", ".yml", ".yaml"}

# '오늘 N'을 날짜 없이 저장하면 다음 날부터 틀린 값이 '오늘'로 보인다(12-07 전광판 사고).
# 숫자 뒤에 ':'가 오는 '오늘 10:15' 같은 시각 표기는 잡지 않는다.
TODAY_NUM = re.compile(r"오늘\s*[+\-]?[\d,]+(?![\d:])")
DATE_MD = re.compile(r"(?<!\d)\d{2}-\d{2}(?!\d)")
FUTURE_TOLERANCE = timedelta(minutes=2)   # 서버·작성자 시계 오차 여유

errors: list[str] = []
warnings: list[str] = []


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


def connection_keys(data: dict) -> list[str]:
    keys = data.get("meta", {}).get("connectionKeys")
    if isinstance(keys, list) and keys:
        return [str(k) for k in keys]
    return list(DEFAULT_CONNECTION_KEYS)


def check_file(path: Path) -> None:
    """data.json · keyring-data.json 공통 검사."""
    name = path.name
    if not path.exists():
        errors.append(f"{name} 파일이 없습니다 ({path})")
        return
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{name} JSON 문법 오류: {exc}")
        return

    for key in REQUIRED_TOP:
        if key not in data:
            errors.append(f"{name}: '{key}' 항목이 없습니다")

    members = data.get("members", [])
    names: set[str] = set()
    archived = bool((data.get("meta") or {}).get(ARCHIVE_FLAG))
    want_count = EXPECTED_MEMBERS.get(path, 4)
    if not isinstance(members, list) or len(members) != want_count:
        errors.append(f"{name}: members 는 {want_count}명이어야 합니다 (현재 {len(members) if isinstance(members, list) else '형식 오류'})" + (
            " — 12-14 정리 뒤 이 파일은 기록물이라 members 는 빈 배열 [] 입니다" if path == KEYRING else ""))
    conn_keys = connection_keys(data)
    task_live = 0
    for m in members if isinstance(members, list) else []:
        mid = m.get("id", "?")
        for key in REQUIRED_MEMBER:
            if key not in m:
                errors.append(f"{name}: {mid}: '{key}' 항목이 없습니다")
        names.add(str(m.get("name", "")))
        tasks = m.get("current")
        if not isinstance(tasks, list):
            errors.append(f"{name}: {mid}: current 는 업무 배열이어야 합니다 (내용이 없으면 빈 배열 [])")
        else:
            for j, t in enumerate(tasks):
                if not isinstance(t, dict):
                    errors.append(f"{name}: {mid}: current[{j}]: 객체여야 합니다")
                    continue
                kind = str(t.get("kind") or t.get("type") or "active").strip().lower()
                label = str(t.get("title") or f"current[{j}]")
                if kind not in TASK_KINDS:
                    errors.append(
                        f"{name}: {mid}: '{label}' kind '{kind}' — active·routine·waiting·done 중 하나여야 합니다"
                    )
                    continue
                if kind != "done":
                    task_live += 1
                pr = t.get("progress")
                if pr is not None:
                    if isinstance(pr, bool) or not isinstance(pr, (int, float)) or not (0 <= pr <= 100):
                        errors.append(f"{name}: {mid}: '{label}' progress 는 0~100 숫자여야 합니다 (현재 {pr!r})")
                    elif pr >= 100:
                        warnings.append(
                            f"{name}: {mid}: '{label}' progress 가 {pr}% 입니다 — 100%는 진행률이 아니라 완료 뜻으로 읽힙니다. 끝났으면 done, 심사·화신 대기는 waiting, 매일 도는 일은 routine 으로 kind 를 바꿔 주세요"
                        )
                elif kind == "active":
                    warnings.append(f"{name}: {mid}: '{label}' 가 active 인데 progress 가 없습니다 (0%로 보입니다)")
        desk = m.get("desk") or {}
        if not isinstance(desk, dict) or "x" not in desk or "y" not in desk:
            errors.append(f"{name}: {mid}: desk.x / desk.y 가 필요합니다")
        conn = m.get("connections") or {}
        for key in conn_keys:
            if key not in conn:
                warnings.append(f"{name}: {mid}: connections.{key} 값이 없습니다 (연동 여부 표시가 비게 됩니다)")
        for opt in ("tag", "badge"):
            pos = m.get(opt)
            if pos is None:
                continue
            if not isinstance(pos, dict) or not all(isinstance(pos.get(k), (int, float)) for k in ("x", "y")):
                errors.append(f"{name}: {mid}: {opt} 는 x·y 숫자여야 합니다")
            elif not (0 <= pos["x"] <= 100 and 0 <= pos["y"] <= 100):
                errors.append(f"{name}: {mid}: {opt}.x·y 는 0~100 사이 백분율입니다")
        spot = m.get("hotspot")
        if spot is None:
            warnings.append(f"{name}: {mid}: hotspot 이 없습니다 (캐릭터 클릭 영역이 기본값으로 그려집니다)")
        elif not isinstance(spot, dict) or not all(isinstance(spot.get(k), (int, float)) for k in ("x", "y", "w", "h")):
            errors.append(f"{name}: {mid}: hotspot 은 x·y·w·h 숫자여야 합니다")
        else:
            if not (0 <= spot["x"] <= 100 and 0 <= spot["y"] <= 100):
                errors.append(f"{name}: {mid}: hotspot.x·y 는 0~100 사이 백분율입니다")
            if spot["w"] <= 0 or spot["h"] <= 0:
                errors.append(f"{name}: {mid}: hotspot.w·h 는 0보다 커야 합니다")
            if spot["x"] + spot["w"] > 101 or spot["y"] + spot["h"] > 101:
                warnings.append(f"{name}: {mid}: hotspot 이 배경 밖으로 나갑니다")

    if path == KEYRING and members:
        # 12-14: 6명 정리 뒤에는 이 파일에 현행 인원을 다시 채우지 않는다(사무실 2는 기록 화면이다).
        errors.append(f"{name}: 12-14 키링·브이 6명 정리 뒤 이 파일은 기록물입니다 — members 는 빈 배열이어야 합니다")

    meta = data.get("meta", {})
    meta_active = meta.get("activeTasks")
    if isinstance(meta_active, int) and not isinstance(meta_active, bool) and meta_active != task_live:
        warnings.append(
            f"{name}: meta.activeTasks({meta_active}) 와 완료(done)를 뺀 업무 수({task_live})가 다릅니다"
        )
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?(\+09:00|Z)?", str(meta.get("updatedAt", ""))):
        warnings.append(f"{name}: meta.updatedAt 은 2026-12-01T10:45:00+09:00 형식으로 적어 주세요")
    if not str(meta.get("updatedBy", "")).strip():
        errors.append(f"{name}: meta.updatedBy 에 파일을 고친 이름을 적어 주세요")
    if path == KEYRING and not str(meta.get("updatedBy", "")).startswith(("키링", "브이")) and str(meta.get("updatedBy", "")) != "도킹1":
        warnings.append(f"{name}: meta.updatedBy 는 키링1~4·브이1~2(또는 초기 시드 도킹1)로 적어 주세요")

    # 상단 ‘오늘의 성과’ 칩
    highlights = meta.get("highlights")
    if not isinstance(highlights, list) or not highlights:
        warnings.append(f"{name}: meta.highlights 가 비어 있습니다 (상단 성과 칩이 표시되지 않습니다)")
    else:
        for i, h in enumerate(highlights):
            if not isinstance(h, dict) or not str(h.get("label", "")).strip() or not str(h.get("value", "")).strip():
                errors.append(f"{name}: meta.highlights[{i}]: label 과 value 가 필요합니다")
                continue
            if h.get("tone") and h["tone"] not in TONES:
                warnings.append(f"{name}: meta.highlights[{i}]: tone 은 up·wait·neutral 중 하나입니다 (현재 {h['tone']})")

    check_updated_at(name, meta)
    check_today_stamps(name, data)
    check_summary_numbers(name, data, meta, highlights if isinstance(highlights, list) else [])

    check_links(name, data)

    # 대표님 결재 대기함
    approvals = data.get("pendingApprovals")
    if not isinstance(approvals, list):
        errors.append(f"{name}: pendingApprovals 는 배열이어야 합니다 (대기 안건이 없으면 빈 배열 [])")
        return
    seen_ids: set[str] = set()
    for i, a in enumerate(approvals):
        if not isinstance(a, dict):
            errors.append(f"{name}: pendingApprovals[{i}]: 객체여야 합니다")
            continue
        aid = str(a.get("id", "?"))
        for key in REQUIRED_APPROVAL:
            if not str(a.get(key, "")).strip():
                errors.append(f"{name}: pendingApprovals[{i}]({aid}): '{key}' 값이 비었습니다")
        if a.get("urgency") not in URGENCIES:
            errors.append(f"{name}: pendingApprovals[{i}]({aid}): urgency 는 긴급·보통·낮음 중 하나입니다 (현재 {a.get('urgency')!r})")
        if "due" in a and not str(a.get("due", "")).strip():
            warnings.append(f"{name}: pendingApprovals[{i}]({aid}): due 가 비었습니다 (urgency 값이 대신 표시됩니다)")
        if aid in seen_ids:
            errors.append(f"{name}: pendingApprovals: id '{aid}' 가 중복입니다")
        seen_ids.add(aid)
        if names and str(a.get("owner", "")) not in names:
            warnings.append(f"{name}: pendingApprovals[{i}]({aid}): owner '{a.get('owner')}' 가 members 의 이름과 다릅니다 (색 점이 기본색으로 나옴)")

    check_revenue_board(name, data, names, allow_empty=archived)
    check_deadlines(name, data, names)
    check_review_pipeline(name, data, names)
    check_number_labels(name, data)


def amounts(text: str) -> list[int]:
    """문자열 안의 숫자를 금액으로 읽는다 (천 단위 쉼표·원·$·+ 는 무시)."""
    return [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", str(text))]


def check_links(name: str, data: dict) -> None:
    """links 는 주소 문자열을 가진 객체여야 하고, 상대 경로는 office/ 밖으로 나가면 안 된다."""
    links = data.get("links")
    if not isinstance(links, dict) or not links:
        errors.append(f"{name}: links 는 문서 링크를 담은 객체여야 합니다")
        return
    for key, link in links.items():
        if not isinstance(link, dict) or not str(link.get("url", "")).strip():
            errors.append(f"{name}: links.{key}.url 이 비었습니다")
            continue
        url = str(link["url"])
        if not re.match(r"^https?://", url) and (".." in url or url.startswith("/")):
            errors.append(f"{name}: links.{key}.url 은 office/ 안의 상대 경로이거나 http(s) 주소여야 합니다 (현재 '{url}')")
        if not str(link.get("label", "")).strip():
            warnings.append(f"{name}: links.{key}.label 이 비었습니다 (링크 이름이 키로 표시됩니다)")


def check_today_stamps(name: str, data: dict) -> None:
    """'오늘 N'에는 그 값이 측정된 날짜(MM-DD)를 같이 적었는지 본다.

    전광판은 오늘 값을 그대로 '오늘'로 보여준다. 날짜 없는 '오늘 16'이 5일 동안
    '오늘'로 표시된 12-07 사고를 막기 위해, 전광판이 읽는 칸(revenueBoard의
    exposure·status·metric·value)과 오늘 적립 문구는 날짜가 없으면 실패로 둔다.
    """
    fields: list[tuple[str, str]] = []
    board = data.get("revenueBoard") if isinstance(data.get("revenueBoard"), dict) else {}
    for group in ("domestic", "global"):
        for c in board.get(group) or []:
            if not isinstance(c, dict):
                continue
            for key in ("exposure", "status", "metric", "value"):
                if isinstance(c.get(key), str):
                    fields.append((f"revenueBoard[{c.get('id')}].{key}", c[key]))
    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    for key in ("todayPointsNote",):
        if isinstance(meta.get(key), str):
            fields.append((f"meta.{key}", meta[key]))
    for i, h in enumerate(meta.get("highlights") or []):
        if not isinstance(h, dict):
            continue
        for key in ("value", "note"):
            if isinstance(h.get(key), str):
                fields.append((f"meta.highlights[{i}]({h.get('label', '?')}).{key}", h[key]))

    for label, text in fields:
        for hit in TODAY_NUM.finditer(text):
            head = text[max(0, hit.start() - 40):hit.start()]
            if DATE_MD.search(head):
                continue
            errors.append(
                f"{name}: {label} — '{hit.group(0)}'에 기준 날짜가 없습니다"
                " → '12-07 10:04 · 오늘 방문 2'처럼 MM-DD(시각)를 앞에 붙여 주세요"
            )
            break


def check_updated_at(name: str, meta: dict) -> None:
    """meta.updatedAt이 미래 시각이면 실패 — 12-07 10:01 커밋이 10:20으로 적혀
    전광판 헤더가 16분 앞선 시각을 '기준'으로 보여준 사고를 막는다."""
    raw = str(meta.get("updatedAt", "")).strip()
    stamp = parse_day(raw)
    if stamp is None:
        return
    now = datetime.now(timezone(timedelta(hours=9)))
    if stamp > now + FUTURE_TOLERANCE:
        errors.append(
            f"{name}: meta.updatedAt({raw})이 현재 시각({now.strftime('%Y-%m-%dT%H:%M:%S+09:00')})보다"
            " 미래입니다 — 실제로 고친 시각으로 적어 주세요"
        )


def check_summary_numbers(name: str, data: dict, meta: dict, highlights: list) -> None:
    """3초 요약·블로그 편수처럼 두 곳 이상에 적히는 숫자가 서로 맞는지 본다.

    같은 금액·편수를 성과 칩과 revenueBoard·blogCounts 에 나눠 적으면 한쪽만 고쳐
    화면과 문서가 어긋납니다. 어긋나면 배포 전에 이 검사기가 막습니다.
    """
    points = meta.get("todayPoints")
    if points is None:
        warnings.append(f"{name}: meta.todayPoints 가 없습니다 (3초 요약 '오늘 적립'을 성과 칩에서 추정합니다)")
    elif isinstance(points, bool) or not isinstance(points, (int, float)) or points < 0:
        errors.append(f"{name}: meta.todayPoints 는 0 이상의 숫자(원)여야 합니다 (현재 {points!r})")
    else:
        want = int(points)
        chip = [h for h in highlights if isinstance(h, dict) and re.search(r"출석|포인트|적립", str(h.get("label", "")))]
        if chip:
            text = str(chip[0].get("value", ""))
            if want not in amounts(text):
                errors.append(f"{name}: meta.todayPoints({want})와 성과 칩 '{chip[0].get('label')} {text}' 의 금액이 다릅니다")
        board = data.get("revenueBoard") if isinstance(data.get("revenueBoard"), dict) else {}
        for group in ("domestic", "global"):
            for c in board.get(group) or []:
                if not isinstance(c, dict) or str(c.get("valueNote", "")).strip() != "오늘 적립":
                    continue
                text = str(c.get("value", ""))
                if want not in amounts(text):
                    errors.append(f"{name}: meta.todayPoints({want})와 수익 보드 '{c.get('name')}' 값 '{text}' 이 다릅니다")

    bc = meta.get("blogCounts")
    if not isinstance(bc, dict):
        if name == "data.json":
            warnings.append(f"{name}: meta.blogCounts 가 없습니다 (블로그 편수 불일치 자동 점검이 꺼집니다)")
        return
    for key in ("published", "public", "neighbor", "drafts"):
        value = bc.get(key)
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            errors.append(f"{name}: meta.blogCounts.{key} 는 0 이상의 정수여야 합니다 (현재 {value!r})")
    pub, public, neighbor = bc.get("published"), bc.get("public"), bc.get("neighbor")
    if all(isinstance(v, int) and not isinstance(v, bool) for v in (pub, public, neighbor)):
        if pub != public + neighbor:
            errors.append(f"{name}: meta.blogCounts: published({pub}) 가 public({public}) + neighbor({neighbor}) 와 다릅니다")
    chip = [h for h in highlights if isinstance(h, dict) and "블로그" in str(h.get("label", ""))]
    drafts = bc.get("drafts")
    if chip and isinstance(pub, int) and isinstance(drafts, int):
        text = str(chip[0].get("value", ""))
        numbers = amounts(text)
        if pub not in numbers or drafts not in numbers:
            errors.append(
                f"{name}: meta.highlights 의 블로그 칩 값 '{text}' 이 meta.blogCounts(발행 {pub} · 임시 {drafts})와 다릅니다"
            )


def check_revenue_board(name: str, data: dict, names: set[str], allow_empty: bool = False) -> None:
    """수익·트랙션 보드: 국내·해외 두 그룹과 채널 한 건의 모양을 검사한다."""
    board = data.get("revenueBoard")
    if not isinstance(board, dict):
        errors.append(f"{name}: revenueBoard 는 객체({{domestic:[], global:[]}})여야 합니다")
        return
    if not str(board.get("asOf", "")).strip() or parse_day(board.get("asOf")) is None:
        warnings.append(f"{name}: revenueBoard.asOf 는 ISO 시각(2026-12-01T12:04:00+09:00)으로 적어 주세요")
    if not isinstance(board.get("summary"), dict):
        warnings.append(f"{name}: revenueBoard.summary 가 없습니다 (상단 국내·해외 합계 타일이 비게 됩니다)")
    seen: set[str] = set()
    for group in ("domestic", "global"):
        channels = board.get(group)
        if not isinstance(channels, list) or (not channels and not allow_empty):
            errors.append(f"{name}: revenueBoard.{group} 는 채널을 1건 이상 담은 배열이어야 합니다")
            continue
        for i, c in enumerate(channels):
            if not isinstance(c, dict):
                errors.append(f"{name}: revenueBoard.{group}[{i}]: 객체여야 합니다")
                continue
            cid = str(c.get("id", "?"))
            for key in REQUIRED_REVENUE:
                if not str(c.get(key, "")).strip():
                    errors.append(f"{name}: revenueBoard.{group}[{i}]({cid}): '{key}' 값이 비었습니다")
            if c.get("tone") not in REVENUE_TONES:
                errors.append(f"{name}: revenueBoard.{group}[{i}]({cid}): tone 은 up·wait·zero·neutral 중 하나입니다 (현재 {c.get('tone')!r})")
            if c.get("state") not in REVENUE_STATES:
                errors.append(f"{name}: revenueBoard.{group}[{i}]({cid}): state 는 접음·유지·신규 중 하나입니다 (현재 {c.get('state')!r})")
            if len(str(c.get("exposure", "")).strip()) < 2:
                errors.append(f"{name}: revenueBoard.{group}[{i}]({cid}): exposure(노출 지표)를 한 줄 적어 주세요")
            if names and str(c.get("owner", "")) not in names:
                warnings.append(f"{name}: revenueBoard.{group}[{i}]({cid}): owner '{c.get('owner')}' 가 members 의 이름과 다릅니다")
            if not re.search(r"\d", str(c.get("value", ""))):
                warnings.append(f"{name}: revenueBoard.{group}[{i}]({cid}): value 에 금액 숫자가 없습니다 (0원·$0 처럼 적어 주세요)")
            if cid in seen:
                errors.append(f"{name}: revenueBoard: id '{cid}' 가 중복입니다")
            seen.add(cid)


def check_deadlines(name: str, data: dict, names: set[str]) -> None:
    """마감 타임라인: 날짜가 해석되고 D-Day 순으로 정렬돼 있는지 본다."""
    rows = data.get("deadlines")
    if not isinstance(rows, list):
        errors.append(f"{name}: deadlines 는 배열이어야 합니다 (마감이 없으면 빈 배열 [])")
        return
    prev = None
    for i, d in enumerate(rows):
        if not isinstance(d, dict):
            errors.append(f"{name}: deadlines[{i}]: 객체여야 합니다")
            continue
        title = str(d.get("title", f"deadlines[{i}]"))
        for key in REQUIRED_DEADLINE:
            if not str(d.get(key, "")).strip():
                errors.append(f"{name}: deadlines[{i}]({title}): '{key}' 값이 비었습니다")
        start = parse_day(d.get("date"))
        if start is None:
            errors.append(f"{name}: deadlines[{i}]({title}): date 를 2026-12-02 또는 2026-12-02T17:00:00+09:00 형식으로 적어 주세요")
        end = parse_day(d.get("dateEnd"))
        if d.get("dateEnd") and end is None:
            errors.append(f"{name}: deadlines[{i}]({title}): dateEnd 형식이 잘못됐습니다")
        if start and end and end < start:
            errors.append(f"{name}: deadlines[{i}]({title}): dateEnd 가 date 보다 빠릅니다")
        if not isinstance(d.get("urgent"), bool):
            errors.append(f"{name}: deadlines[{i}]({title}): urgent 는 true·false 여야 합니다")
        if names and str(d.get("owner", "")) not in names:
            warnings.append(f"{name}: deadlines[{i}]({title}): owner '{d.get('owner')}' 가 members 의 이름과 다릅니다")
        if start:
            if prev and start < prev:
                warnings.append(f"{name}: deadlines[{i}]({title}): D-Day 순이 아닙니다 (화면은 자동 정렬하지만 JSON도 맞춰 주세요)")
            prev = start
            # 화면은 날짜로 D-Day를 다시 계산하지만, JSON을 읽는 사람·에이전트는
            # 적힌 dDay를 그대로 믿는다. 12-07 점검에서 두 파일 23건이 하루 이상
            # 어긋나 있었다(12-07 마감이 D-1). 저장값도 오늘 기준으로 맞춘다.
            days_left = (start.date() - datetime.now(timezone(timedelta(hours=9))).date()).days
            want = "D-DAY" if days_left == 0 else (f"D-{days_left}" if days_left > 0 else f"D+{-days_left}")
            stored = str(d.get("dDay", "")).strip()
            if stored and stored != want:
                warnings.append(
                    f"{name}: deadlines[{i}]({title}): dDay '{stored}' 가 오늘 기준 '{want}' 와 다릅니다"
                    " — 날짜가 지나면 JSON의 dDay도 같이 고쳐 주세요"
                )


def check_review_pipeline(name: str, data: dict, names: set[str]) -> None:
    """검수 파이프라인: 담당·검수자·상태·시각을 검사한다."""
    rows = data.get("reviewPipeline")
    if not isinstance(rows, list):
        errors.append(f"{name}: reviewPipeline 는 배열이어야 합니다 (진행 중인 검수가 없으면 빈 배열 [])")
        return
    seen: set[str] = set()
    for i, r in enumerate(rows):
        if not isinstance(r, dict):
            errors.append(f"{name}: reviewPipeline[{i}]: 객체여야 합니다")
            continue
        rid = str(r.get("id", "?"))
        for key in REQUIRED_PIPELINE:
            if not str(r.get(key, "")).strip():
                errors.append(f"{name}: reviewPipeline[{i}]({rid}): '{key}' 값이 비었습니다")
        if r.get("statusTone") not in PIPELINE_TONES:
            errors.append(f"{name}: reviewPipeline[{i}]({rid}): statusTone 은 ok·run·wait 중 하나입니다 (현재 {r.get('statusTone')!r})")
        if parse_day(r.get("updatedAt")) is None:
            errors.append(f"{name}: reviewPipeline[{i}]({rid}): updatedAt 은 ISO 시각으로 적어 주세요")
        if names and str(r.get("author", "")) not in names:
            warnings.append(f"{name}: reviewPipeline[{i}]({rid}): author '{r.get('author')}' 가 members 의 이름과 다릅니다")
        if names and not any(n in str(r.get("reviewer", "")) for n in names) and "도킹" not in str(r.get("reviewer", "")):
            warnings.append(f"{name}: reviewPipeline[{i}]({rid}): reviewer 에 담당 이름이나 피클(도킹) 이름이 없습니다")
        if rid in seen:
            errors.append(f"{name}: reviewPipeline: id '{rid}' 가 중복입니다")
        seen.add(rid)


NUMBER_LABEL = re.compile(r"^(도킹|키링|브이)\d+\s+(\d+(-\d+)?호|상시)\s*\(")


def check_number_labels(name: str, data: dict) -> None:
    """업무 제목이 프로젝트 번호표(`도킹N M호 (쉬운 한국어)`)로 시작하는지 본다.

    카드·보고·대화에서 같은 프로젝트를 다른 이름으로 부르지 않도록 12-02에 정한 규칙이다.
    번호가 없는 일회성 작업은 completed로 옮기면 되므로 오류가 아니라 경고로 둔다.
    """
    for m in data.get("members", []) if isinstance(data.get("members"), list) else []:
        if not isinstance(m, dict):
            continue
        who = m.get("name") or m.get("id") or "?"
        for j, t in enumerate(m.get("current") or []):
            if not isinstance(t, dict):
                continue
            title = str(t.get("title", "")).strip()
            if not NUMBER_LABEL.match(title):
                warnings.append(
                    f"{name}: {who}: current[{j}] '{title}' 에 프로젝트 번호표가 없습니다"
                    f" — `도킹N M호 (쉬운 한국어)` 형식으로 적어 주세요"
                )


def check_meetings() -> None:
    """보존 회의록 자리와 템플릿이 있는지 본다.

    2026-12-14: 키링 하위부서 종료로 keyring/ 전체가 승계 자산·기록 보관소가 됐다.
    옛 회의록(12-14 이전)은 그때 쓴 형식 그대로 보존하는 것이 원칙이라 절 이름 검사는
    하지 않는다 — 지금도 쓰는 검수 회의록(12-14 이후)만 '안건·결정·피클 검수' 절을 본다.
    """
    meetings = ROOT / "keyring" / "meetings"
    readme = ROOT / "keyring" / "README.md"
    if not readme.exists():
        errors.append("keyring/README.md 가 없습니다 (승계 자산·기록 보관 안내 문서)")
    if not meetings.is_dir():
        errors.append("keyring/meetings/ 폴더가 없습니다 (회의록 자리)")
        return
    template = meetings / "00-template.md"
    if not template.exists():
        errors.append("keyring/meetings/00-template.md 가 없습니다 (회의록 템플릿)")
    for path in sorted(meetings.glob("*.md")):
        head = path.name[:10]
        try:
            day = datetime.strptime(head, "%Y-%m-%d").date()
        except ValueError:
            continue
        if day < datetime(2026, 12, 14).date():
            continue          # 12-14 이전 회의록은 보존 기록 — 형식 그대로 둔다
        text = path.read_text(encoding="utf-8")
        for need in ("안건", "결정", "피클 검수"):
            if need not in text:
                warnings.append(f"keyring/meetings/{path.name}: '{need}' 절이 없습니다 (회의록 형식 확인)")


def _self_url_spans(text: str) -> list:
    """저장소 자기 공개 주소가 차지하는 구간 — 이 안의 계정 이름은 개인정보로 보지 않는다."""
    spans = []
    for m in re.finditer(r"github\.com[:/]+([A-Za-z0-9._-]+)/", text):
        spans.append((m.start(), m.end() + 200))
    for m in re.finditer(r"([A-Za-z0-9._-]+)\.github\.io", text):
        spans.append((m.start(), m.end()))
    return spans


def _commit_slug_spans(text: str) -> list[tuple[int, int]]:
    """`commit:{owner}/{repo}@{sha}` 근거 표기의 구간 — 저장소 소유자 이름은 공개 정보다.

    12-14: 도킹3이 다른 저장소 커밋을 근거로 적으면서 `commit:rh9ak9dnj-svg/global-invoice-api@d935a89`
    처럼 주소가 아닌 슬러그를 썼다(지시 T-215: 저장소까지 적어라). 이 이름은 이 사이트의
    공개 저장소 소유자와 같은 값이고 github.com 주소에도 그대로 나오므로,
    주소 안의 이름과 같이 개인정보로 보지 않는다. 사람 이름·메일·전화 검사는 그대로다.
    """
    spans = []
    for m in re.finditer(r"\bcommit:[A-Za-z0-9._-]+/[A-Za-z0-9._-]+@[0-9a-f]{7,40}\b", text):
        spans.append((m.start(), m.end()))
    return spans


def _url_spans(text: str):
    """링크(URL) 안쪽 구간 — 숫자 ID·경로를 개인정보로 오인하지 않기 위한 예외 범위.

    12-12: Etsy 정책 주소의 문서 ID(`…/legal/policy/ai/1698401410485`)가
    주민등록번호 형태(13자리)로 잡혀 회의록 2행이 영구히 '검사 실패'가 됐다.
    URL 안의 숫자는 개인 식별번호가 아니므로 이 구간만 예외로 둔다.
    이메일 주소·전화번호·실명 검사는 그대로다.
    """
    spans = []
    for m in re.finditer(r"https?://[^\s)\]>'\"`]+|www\.[^\s)\]>'\"`]+", text):
        spans.append((m.start(), m.end()))
    # 스키마 없이 적은 주소(`etsy.com/legal/policy/ai/1698401410485`)도 같은 예외다.
    for m in re.finditer(r"\b(?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,}/[^\s)\]>'\"`]+", text):
        spans.append((m.start(), m.end()))
    return spans


URL_EXEMPT_LABELS = ("주민등록번호 형태", "휴대폰 번호")


def check_secrets() -> None:
    """office/ 아래 텍스트 파일 전체에서 개인정보 패턴을 찾는다 (keyring/ 하위 포함)."""
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = path.relative_to(ROOT)
        spans = _self_url_spans(text) + _commit_slug_spans(text)
        url_spans = _url_spans(text)
        for pattern, label in FORBIDDEN:
            for hit in pattern.finditer(text):
                if label in URL_EXEMPT_LABELS and any(a <= hit.start() and hit.end() <= b for a, b in url_spans):
                    continue
                # 도메인 없이 경로만 적은 인용(`/legal/policy/ai/1698401410485`)도 같은 예외다.
                # 경로 한 칸(‘/’ 뒤)의 긴 숫자는 문서 ID이지 개인 식별번호가 아니다.
                if (label in URL_EXEMPT_LABELS and hit.start() > 0 and text[hit.start() - 1] == "/"
                        and len(hit.group(0)) >= 10):
                    continue
                # GitHub가 커밋 작성자용으로 주는 noreply 주소는 개인 메일이 아니라
                # 오히려 개인 메일 노출을 막는 값이다(키링2가 이 주소로 교정).
                if label == "이메일 주소" and hit.group(0).endswith("@users.noreply.github.com"):
                    continue
                # 주민등록번호 형태는 앞 6자리가 실제 날짜(YYMMDD)일 때만 인정한다.
                # 12-15: KDP A+ 콘텐츠 ID(1797221022295)의 7번째 자리가 우연히 1이라
                #        영구 '검사 실패'가 됐다. 실수치는 늘 유효한 생년월일을 갖는다.
                if label == "주민등록번호 형태":
                    d6 = re.sub(r"\D", "", hit.group(0))[:6]
                    try:
                        mm, dd = int(d6[2:4]), int(d6[4:6])
                    except (ValueError, IndexError):
                        mm = dd = 0
                    if not (1 <= mm <= 12 and 1 <= dd <= 31):
                        continue
                if label == "계정 식별자" and any(a <= hit.start() and hit.end() <= b for a, b in spans):
                    continue
                line = text[: hit.start()].count("\n") + 1
                errors.append(f"{rel}:{line} 에 {label}로 보이는 문자열이 있습니다 → '{hit.group(0)}'")


def main() -> int:
    for target in TARGETS:
        check_file(target)
    check_meetings()
    check_secrets()
    for w in warnings:
        print(f"경고: {w}")
    if errors:
        print("\n검사 실패:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(
        "office 검사 통과: data.json · keyring-data.json 형식 정상, "
        "회의 문서 정상, 개인정보 패턴 0건"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
