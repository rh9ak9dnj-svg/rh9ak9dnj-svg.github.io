#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""회차 시작 1커맨드 — 이걸 돌려야 내 커밋·푸시가 열린다.

  python3 office/round_sync.py --id doking3

하는 일
 1) 이번 회차(round.json) · 내 지시(inbox/{id}.json) · 계정 상태(registry) · 메일 요약(mailfeed) · 내 카드 요약을 30줄 안으로 출력
 2) 확인 기록을 office/.state/round-{id}.json 에 남긴다  ← push.sh 가 이 기록(회차ID·인박스 체크섬)을 검사한다
 3) --beat 를 주면 내 카드의 beat.at·beat.round 를 지금 시각으로 바꾼다(파일만 고친다 — 커밋은 push.sh)

왜 필요한가: 12-09 실측에서 '지시를 못 받았다'와 '실행하지 않았다'를 12시간 동안 구분하지 못했다.
이 기록이 있으면 12:00·18:30 검수가 '인박스를 안 읽은 사람'과 '읽고 안 한 사람'을 나눠 센다.
"""
import hashlib
import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
OFFICE = os.path.dirname(os.path.abspath(__file__))
AGENT_IDS = ["doking1", "doking2", "doking3", "doking4"]


def path(*p):
    return os.path.join(OFFICE, *p)


def load(p, default=None):
    try:
        with open(p, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def sha(paths):
    h = hashlib.sha256()
    for p in paths:
        try:
            with open(p, "rb") as f:
                h.update(f.read())
        except Exception:
            h.update(b"<missing>")
    return h.hexdigest()[:16]


def _env_token_status(tok):
    try:
        req = urllib.request.Request("https://api.github.com/user", headers={
            "Authorization": "Bearer " + tok, "User-Agent": "doking-office-round-sync",
            "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(req, timeout=8) as res:
            return "ok" if res.status == 200 else "401"
    except urllib.error.HTTPError as e:
        return "401" if e.code in (401, 403) else "error:%s" % e.code
    except Exception:
        return "error"


def _gh_cli_status():
    """환경변수 토큰과 별개로 gh CLI 가 실제로 인증돼 있는지 본다.
    (12-14 실측: GH_TOKEN 은 401 인데 `gh api user` 는 200 — 커밋·푸시는 gh 자격증명으로 되고 있었다.
     그때마다 beat 에 auth=401 이 찍혀 '토큰 실패'와 '작업 안 함'을 다시 섞었다.)"""
    try:
        r = subprocess.run(["gh", "api", "user", "--jq", ".login"], capture_output=True, text=True, timeout=10)
        return "ok" if r.returncode == 0 and r.stdout.strip() else "401"
    except Exception:
        return "error"


def selftest():
    """토큰 셀프테스트 — 회차 시작에 GET /user 로 401 을 즉시 구분한다.
    (12-08: 401 과 '실행 안 함'을 12시간 동안 구분하지 못했다. 토큰이 없으면 'none'.)
    12-14 보완: 환경변수 토큰이 없거나 401 이어도 gh CLI 로 인증돼 있으면 'ok' — 실제 커밋 경로가 살아 있기 때문이다."""
    tok = os.environ.get("HQ_TOKEN") or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    env = _env_token_status(tok) if tok else "none"
    if env == "ok":
        return "ok"
    gh = _gh_cli_status()
    if gh == "ok":
        return "ok"
    return env if env != "none" else gh


def main():
    argv = sys.argv[1:]
    aid = ""
    beat = "--beat" in argv
    auth = ""
    for i, a in enumerate(argv):
        if a == "--id" and i + 1 < len(argv):
            aid = argv[i + 1]
        if a == "--auth" and i + 1 < len(argv):
            auth = argv[i + 1]
    if not auth:
        auth = selftest()
    if aid not in AGENT_IDS:
        print("사용: python3 office/round_sync.py --id %s [--auth ok|401|none] [--beat]" % (aid or "{내 id}"))
        print("  id: " + ", ".join(AGENT_IDS))
        return 2

    rnd = load(path("round.json"), {}) or {}
    inbox = load(path("inbox", aid + ".json"), {}) or {}
    card = load(path("agents", aid + ".json"), {}) or {}
    reg = load(path("registry", aid + ".json"), {}) or {}
    feed = load(path("registry", "mailfeed.json"), {}) or {}
    dec = []
    try:
        with open(path("decisions", aid + ".jsonl"), "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    dec.append(json.loads(line))
    except Exception:
        pass

    now = datetime.now(KST)
    print("┌ 이번 회차  %s" % (rnd.get("id") or "(없음)"))
    print("│ %s" % (rnd.get("label") or ""))
    print("│ 시작 %s · 마감 %s · 상태 %s" % (rnd.get("start") or "-", rnd.get("due") or "-", rnd.get("status") or "-"))
    common = rnd.get("common") or []
    if common:
        print("│ 공통 안건 " + " · ".join("%s %s" % (c.get("id"), c.get("title")) for c in common[:3]))
    print("├ 내 지시  %d건  (%s)" % (len(inbox.get("items") or []), aid))
    for it in (inbox.get("items") or [])[:6]:
        print("│ [ ] %-5s %s" % (it.get("id"), (it.get("title") or "")[:70]))
        if it.get("due"):
            print("│        마감 %s" % it.get("due"))
    if not (inbox.get("items") or []):
        print("│ (없음) — 도킹1에게 요청하세요")
    print("├ 계정 상태  내 서비스 %d건" % len(reg.get("services") or []))
    for s in (reg.get("services") or [])[:4]:
        print("│ %s — %s · 확인 %s%s" % (s.get("name"), s.get("status"), s.get("lastCheck") or "-",
                                         (" · " + s.get("issue")) if s.get("issue") else ""))
    items = (feed.get("items") or [])[:3]
    print("├ 메일 요약  %s" % (("%d건" % len(feed.get("items") or [])) if feed.get("items") else "(없음)"))
    for m in items:
        print("│ %s %s — %s" % (m.get("at"), m.get("service"), (m.get("line") or "")[:60]))
    beat_at = ((card.get("beat") or {}).get("at")) or ""
    print("├ 내 카드  현재 %d · 완료 %d · 결재 요청 %d · 결정 %d" % (
        len(card.get("current") or []), len(card.get("completed") or []),
        len(card.get("requests") or []), len(dec)))
    print("│ beat %s" % (beat_at or "없음(이번 회차 미기록)"))
    print("└ 다음: 작업 → `python3 office/check_agent.py office/agents/%s.json` → `bash office/push.sh %s \"메시지\"`" % (aid, aid))

    # 확인 기록 — 회차ID · 인박스 체크섬 · 시각
    state = {
        "id": aid, "round": rnd.get("id") or "", "at": now.strftime("%Y-%m-%dT%H:%M:%S+09:00"),
        "inboxSha": sha([path("inbox", aid + ".json"), path("round.json")]),
        "auth": auth,
    }
    os.makedirs(path(".state"), exist_ok=True)
    with open(path(".state", "round-%s.json" % aid), "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=1)

    if beat:
        if not isinstance(card, dict) or not card.get("id"):
            print("!! 내 카드 파일이 없어 beat 를 적지 못했습니다: office/agents/%s.json" % aid)
            return 1
        card.setdefault("beat", {})
        card["beat"]["at"] = now.strftime("%Y-%m-%dT%H:%M:%S+09:00")
        card["beat"]["round"] = rnd.get("id") or ""
        card["beat"]["auth"] = auth
        with open(path("agents", aid + ".json"), "w", encoding="utf-8") as f:
            json.dump(card, f, ensure_ascii=False, indent=1)
            f.write("\n")
        print("● beat 기록 — %s · %s · auth=%s (커밋은 push.sh)" % (aid, card["beat"]["at"], auth))
    return 0


if __name__ == "__main__":
    sys.exit(main())
