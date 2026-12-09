#!/usr/bin/env bash
# git 으로 쓰는 사람(도킹1~4)용 — fetch → rebase → 내 파일 검사 → push, 5회 루프.
#
#   bash office/land.sh doking3 "도킹3 12-10 회차 — Framer 심사 제출"
#
# push.sh 와 같은 회차 잠금을 쓴다. 다른 사람 파일을 스테이징하면 멈춘다.
# --force 계열은 쓰지 않는다(되돌릴 수 없는 작업 금지).
set -u
cd "$(dirname "$0")/.." || exit 1
ID="${1:-}"
MSG="${2:-}"
if [ -z "$ID" ] || [ -z "$MSG" ]; then
  echo "사용: bash office/land.sh {내 id} \"커밋 메시지\"" >&2
  exit 2
fi
exec bash office/push.sh "$ID" "$MSG"
