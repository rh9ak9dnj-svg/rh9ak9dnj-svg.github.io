#!/usr/bin/env bash
# 내 커밋·푸시 — 회차 확인 기록이 없으면 거절한다(12-09 보완 1번).
#
#   bash office/push.sh doking3 "도킹3 12-10 10시 회차 — WonBack FAQ 수정"
#
# 검사 4단계
#  1) 작성자 고정: git config user.name/email 이 내 이름과 noreply 주소인지
#  2) 회차 잠금: office/.state/round-{id}.json 이 있고, 이번 round.json·내 inbox 체크섬과 맞는지
#  3) 내 파일만: 스테이징된 경로가 내 파일(agents/{id}.json, registry/{id}.json, keyring/ 내 산출물)인지
#  4) 내 카드 검사: python3 office/check_agent.py office/agents/{id}.json
# 통과하면 fetch → rebase → push (실패 시 최대 5회). --force 는 쓰지 않는다.
set -u
cd "$(dirname "$0")/.." || exit 1

ID="${1:-}"
MSG="${2:-}"
if [ -z "$ID" ] || [ -z "$MSG" ]; then
  echo "사용: bash office/push.sh {내 id} \"커밋 메시지\"" >&2
  exit 2
fi

case "$ID" in
  doking1) NAME="도킹1"; MAIL="doking1@users.noreply.github.com" ;;
  doking2) NAME="도킹2"; MAIL="doking2@users.noreply.github.com" ;;
  doking3) NAME="도킹3"; MAIL="doking3@users.noreply.github.com" ;;
  doking4) NAME="도킹4"; MAIL="doking4@users.noreply.github.com" ;;
  # 12-14: 키링 1~4·브이 1~2 6명은 정리됐다(도킹 4인 체제). 그 카드는 office/archive/키링브이-2026-12-14/ 에 있다.
  *) echo "✗ 모르는 id: $ID (doking1~4 — 12-14부터 4명만)" >&2; exit 2 ;;
esac

# 1) 작성자
CUR_NAME="$(git config user.name || true)"
CUR_MAIL="$(git config user.email || true)"
if [ "$CUR_NAME" != "$NAME" ] || [ "$CUR_MAIL" != "$MAIL" ]; then
  echo "✗ 작성자가 고정 이름과 다릅니다: 지금 '$CUR_NAME <$CUR_MAIL>' / 필요 '$NAME <$MAIL>'" >&2
  echo "  고친 뒤 다시: git config user.name \"$NAME\" && git config user.email \"$MAIL\"" >&2
  exit 3
fi

# 2) 회차 잠금 — round_sync.py 를 돌린 기록이 이번 회차·이번 인박스와 맞아야 한다
STATE="office/.state/round-${ID}.json"
if [ ! -f "$STATE" ]; then
  echo "✗ 회차 확인 기록이 없습니다: $STATE" >&2
  echo "  먼저: python3 office/round_sync.py --id $ID --beat" >&2
  exit 4
fi
if ! python3 - "$ID" "$STATE" <<'PY'
import hashlib, json, os, sys
aid, state = sys.argv[1], sys.argv[2]
def sha(paths):
    h = hashlib.sha256()
    for p in paths:
        try:
            h.update(open(p, "rb").read())
        except Exception:
            h.update(b"<missing>")
    return h.hexdigest()[:16]
st = json.load(open(state, encoding="utf-8"))
rnd = json.load(open("office/round.json", encoding="utf-8"))
cur = sha(["office/inbox/%s.json" % aid, "office/round.json"])
if st.get("round") != rnd.get("id"):
    print("  회차가 바뀌었습니다: 기록 %s / 지금 %s" % (st.get("round"), rnd.get("id")), file=sys.stderr)
    sys.exit(1)
if st.get("inboxSha") != cur:
    print("  인박스가 바뀌었습니다(새 지시가 왔습니다) — 다시 읽어야 합니다", file=sys.stderr)
    sys.exit(1)
sys.exit(0)
PY
then
  echo "✗ 회차 확인이 지금 인박스와 맞지 않습니다 — python3 office/round_sync.py --id $ID --beat 를 다시 돌리세요" >&2
  exit 4
fi

# 3) 내 파일만 커밋 — 남의 파일이 바뀌어 있으면 아무것도 스테이징하지 않고 멈춘다
#    예외: 도킹1은 회차 발행자다(publish_round.py). 커밋 메시지에 '회차'가 있을 때만
#    office/round.json 과 office/inbox/*.json 쓰기를 허용한다.
ALLOW="^(office/agents/${ID}\.json|office/registry/${ID}\.json|office/keyring/|office/archive/)"
#    office/keyring/ 은 12-14부터 승계 자산 보관소다 — 도킹3(WonBack)·도킹4(Etsy 24종)가 자기 산출물을 여기에 쓴다.
#    도킹1은 검수자다 — board·decisions·report·mailfeed·summary 는 검수 산출물이라 늘 허용하고,
#    회차 발행자이므로 메시지에 '회차'가 있을 때만 round.json·inbox/*.json 을 더 허용한다.
#    12-15: data.json(도킹1 합본 사본)을 허용 목록에 넣었다. 사무실 화면은 agents/*.json 이 아니라
#    data.json 을 읽는데, 이 파일이 막혀 있어 check_all 의 '사본이 카드보다 20시간 오래됨(R-1)' 경고를
#    도킹1이 지울 수 없었다(고칠 수 있는 사람과 써야 하는 사람이 달랐다). 사본은 언제나 카드·보드에서 만든다.
if [ "$ID" = "doking1" ]; then
  ALLOW="${ALLOW}|^office/board/|^office/decisions/|^office/report/|^office/registry/mailfeed\.json$|^office/summary\.json$|^office/data\.json$|^office/[a-z_]+\.py$|^office/push\.sh$"
  # 12-23: 화면(index.html)도 도킹1 파일이다 — data.json 완료 목록이 [object Object] 로 렌더되던 결함을
  # 12-21 까지 도킹1이 고칠 수 없어(허용 목록 밖) 3일 넘게 공개 화면에 남았다. data.json 의 소비자이므로
  # data.json 과 같은 이유(12-15 주석)로 허용 목록에 넣는다. 다른 사람은 쓰지 않는다.
  ALLOW="${ALLOW}|^office/index\.html$"
  if printf '%s' "$MSG" | grep -q "회차"; then
    ALLOW="${ALLOW}|^office/round\.json$|^office/inbox/[a-z0-9]+\.json$"
  fi
fi
BAD="$(git -c core.quotePath=false status --porcelain | sed 's/^...//' | grep -v -E "$ALLOW" || true)"
if [ -n "$BAD" ]; then
  echo "✗ 내 파일이 아닌 변경이 작업 트리에 있습니다:" >&2
  echo "$BAD" | sed 's/^/   /' >&2
  echo "  남의 파일·board·summary·round·data.json 은 읽기만 합니다. 내 변경만 되돌린 뒤 다시 실행하세요." >&2
  echo "  (예: git restore -- 'office/summary.json')" >&2
  exit 5
fi
git add -A
if git diff --cached --quiet; then
  echo "변경 없음 — 커밋할 것이 없습니다."
  exit 0
fi

# 4) 내 카드 검사
if [ -f "office/agents/${ID}.json" ]; then
  if ! python3 office/check_agent.py "office/agents/${ID}.json"; then
    echo "✗ 내 카드 검사에서 막혔습니다 — 위 항목을 고친 뒤 다시 실행하세요." >&2
    exit 6
  fi
fi

git commit -q -m "$MSG" || { echo "✗ commit 실패" >&2; exit 7; }

# 5) rebase 후 push (최대 5회)
for i in 1 2 3 4 5; do
  if git push -q origin HEAD:main 2>/tmp/hq-push-err; then
    echo "✓ push 완료 — $(git log --oneline -1)"
    exit 0
  fi
  if grep -qE "rejected|non-fast-forward|fetch first" /tmp/hq-push-err; then
    echo "  다른 사람 커밋이 먼저 올라갔습니다 — rebase 후 재시도 ($i/5)"
    git fetch -q origin main || true
    git rebase origin/main >/tmp/hq-rebase-out 2>&1 || {
      echo "✗ rebase 충돌 — 내 파일에서만 충돌했는지 확인하세요: /tmp/hq-rebase-out" >&2
      git rebase --abort 2>/dev/null
      exit 8
    }
    continue
  fi
  cat /tmp/hq-push-err >&2
  exit 9
done
echo "✗ 5회 시도에도 push 실패 — /tmp/hq-push-err 확인" >&2
exit 9
