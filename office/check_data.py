#!/usr/bin/env python3
"""office/data.json 검사기.

도킹 1·2·3·4 누구나 data.json을 커밋할 때 GitHub Actions가 이 검사를 돌린다.
- JSON 형식과 필수 항목이 맞는지
- 공개 페이지에 실명·연락처·이메일 같은 개인정보가 들어가지 않았는지

실행: python3 office/check_data.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data.json"

REQUIRED_TOP = ["meta", "links", "members", "securityLog", "securityRules", "reviewRules"]
REQUIRED_MEMBER = [
    "id", "name", "short", "color", "colorDark", "sprite", "desk", "role",
    "mood", "areas", "connections", "current", "completed", "improve",
]

# 공개 페이지에 있으면 안 되는 것들
FORBIDDEN = [
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "이메일 주소"),
    (re.compile(r"\b01[016789][-.\s]?\d{3,4}[-.\s]?\d{4}\b"), "휴대폰 번호"),
    (re.compile(r"\b\d{6}[-]?[1-4]\d{6}\b"), "주민등록번호 형태"),
    (re.compile(r"rh9ak9dnj|kimdoking|doking50|doking23|doking39|doking46"), "계정 식별자"),
    (re.compile(r"도훈|지혜"), "실명"),
    (re.compile(r"(?i)password\s*[:=]|비밀번호\s*[:=]"), "비밀번호 표기"),
]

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
