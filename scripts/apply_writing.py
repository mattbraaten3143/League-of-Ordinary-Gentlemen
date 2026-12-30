"""Put the writer's work into the site data. The writer supplies words; every number comes from the data.

    python3 scripts/apply_writing.py recap  --week N --draft recaps/week-N-draft.json
    python3 scripts/apply_writing.py trades --draft recaps/trades-draft.json
    python3 scripts/apply_writing.py preview --week 15 --draft recaps/week-15-preview-draft.json

recap: the draft is
    {"dek": str,
     "stories": [{"tag": str, "teams": [roster ids], "h": str, "body": str}, ...],   # first = game of the week
     "games":   [{"winner": roster id, "loser": roster id, "h": str, "tag": str, "hot": bool, "t": [paragraphs], "v": one-line verdict}, ...],
     "awards":  [{"a": award name, "who": str, "p": str}, ...],
     "note":    str}
  Team names, records, final scores and game-flow numbers are filled in from
  recaps/week-N-facts.json and the site data, not from the draft. Writes recapPages[N],
  updates the home page editorial (week, dek, stories, awards, recap list) and sets
  league.week = N.

trades: the draft is {trade key: {"headline": str, "takes": {roster id: str}}} for
  tradeAnalysis entries that have no headline yet.

Checks the draft and exits with an error listing every problem instead of writing
anything half-right.
"""
import argparse, json, os, re, sys
from datetime import datetime
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "public", "data", "league-data.json")
SITE = "https://leagueofordinarygentlemen.vercel.app"


def fail(problems):
    sys.exit("apply_writing: draft not applied:\n- " + "\n- ".join(problems))


def first_sentences(text, n=2):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return " ".join(parts[:n])


def recap(week, draft_path):
    d = json.load(open(DATA))
    facts = json.load(open(os.path.join(ROOT, "recaps", f"week-{week}-facts.json")))
    dr = json.load(open(draft_path))
    ft = {int(k): v for k, v in facts["teams"].items()}
    pairs = {frozenset(g["teams"]) for g in facts["games"]}
    ids = set(ft)
    probs = []
    for k in ("dek", "stories", "games", "awards", "note"):
        if not dr.get(k):
            probs.append(f"missing {k}")
    if probs:
        fail(probs)
    seen = set()
    for i, g in enumerate(dr["games"]):
        w, l = g.get("winner"), g.get("loser")
        if frozenset((w, l)) not in pairs:
            probs.append(f"game {i + 1}: {w} vs {l} is not a week {week} matchup")
            continue
        if ft[w]["points"] < ft[l]["points"]:
            probs.append(f"game {i + 1}: {ft[w]['name']} did not beat {ft[l]['name']}")
        seen.add(frozenset((w, l)))
        for k in ("h", "tag", "t", "v"):
            if not g.get(k):
                probs.append(f"game {i + 1}: missing {k}")
    if seen != pairs:
        probs.append(f"games cover {len(seen)} of {len(pairs)} matchups")
    for i, s in enumerate(dr["stories"]):
        if not s.get("h") or not s.get("body") or not s.get("tag"):
            probs.append(f"story {i + 1}: needs tag, h and body")
        if not set(s.get("teams") or []) <= ids:
            probs.append(f"story {i + 1}: unknown roster ids {s.get('teams')}")
    if frozenset(dr["stories"][0].get("teams") or []) not in pairs:
        probs.append("story 1 must be the game of the week, with teams = exactly that game's two roster ids")
    if len(dr["awards"]) < 6:
        probs.append(f"only {len(dr['awards'])} awards (need at least 6)")
    for i, a in enumerate(dr["awards"]):
        if not (a.get("a") and a.get("who") and a.get("p")):
            probs.append(f"award {i + 1}: needs a, who and p")
    if any("<" in json.dumps(x) for x in (dr["dek"], dr["stories"], dr["games"], dr["awards"], dr["note"])):
        probs.append("text must be plain, no HTML tags")
    if probs:
        fail(probs)

    T = d["teams"]
    rec = lambda i: f"{T[str(i)]['w']}-{T[str(i)]['l']}" + (f"-{T[str(i)]['t']}" if T[str(i)].get("t") else "")
    side = lambda i: {"n": ft[i]["name"], "r": rec(i), "p": ft[i]["points"], "f": ft[i]["flow"]}
    url = f"{SITE}/#recap-{week}"
    games = [{"a": side(g["winner"]), "b": side(g["loser"]), "h": g["h"], "tag": g["tag"], "hot": bool(g.get("hot")), "t": g["t"], "v": g["v"]}
             for g in dr["games"]]
    d.setdefault("recapPages", {})[str(week)] = {
        "week": week, "url": url, "dek": dr["dek"],
        "stories": [{"h": s["h"], "body": s["body"]} for s in dr["stories"]],
        "games": games, "awards": dr["awards"], "note": dr["note"]}

    ed = d.setdefault("editorial", {})
    prev = [s for s in ed.get("stories", []) if s.get("week") == week - 1][:3]
    ed["week"] = week
    ed["updated"] = datetime.now(ZoneInfo("America/Chicago")).strftime("%Y-%m-%d")
    ed["dek"] = dr["dek"]
    ed["stories"] = [{"week": week, "tag": s["tag"], "teams": s["teams"], "h": s["h"], "body": s["body"]} for s in dr["stories"]] + \
                    [{**s, "tag": f"Week {week - 1}", "body": first_sentences(s["body"])} for s in prev]
    ed["awards"] = dr["awards"][:6]
    ed["recaps"] = [{"week": week, "url": url, "h": dr["stories"][0]["h"]}] + [r for r in ed.get("recaps", []) if r.get("week") != week]
    d["league"]["week"] = week
    json.dump(d, open(DATA, "w"), separators=(",", ":"), ensure_ascii=False)
    print(json.dumps({"recapApplied": week, "games": len(games), "stories": len(dr["stories"]), "awards": len(dr["awards"])}))


def trades(draft_path):
    d = json.load(open(DATA))
    dr = json.load(open(draft_path))
    by = {t["key"]: t for t in d.get("tradeAnalysis", [])}
    probs, done = [], []
    for k, w in dr.items():
        t = by.get(k)
        if not t:
            probs.append(f"{k}: no such trade")
            continue
        sides = {str(s["id"]) for s in t["sides"]}
        if not w.get("headline") or "<" in w["headline"]:
            probs.append(f"{k}: needs a plain-text headline")
        if set(map(str, (w.get("takes") or {}))) != sides:
            probs.append(f"{k}: takes must cover exactly roster ids {sorted(sides)}")
    if probs:
        fail(probs)
    for k, w in dr.items():
        by[k]["headline"] = w["headline"]
        by[k]["takes"] = {str(r): v for r, v in w["takes"].items()}
        done.append(k)
    json.dump(d, open(DATA, "w"), separators=(",", ":"), ensure_ascii=False)
    print(json.dumps({"tradesWritten": done}))


def preview(week, draft_path):
    """Playoff preview. The draft is
    {"title": str, "dek": str (one or two sentences for the home card),
     "intro": [paragraphs: the season so far],
     "seeds": {"1": roster id, ..., "6": roster id},
     "matchups": [{"name": matchup title, "teams": [higher seed id, lower seed id], "t": [paragraphs], "x": [X-factor paragraphs], "pick": str}, ...],
     "road": [paragraphs: what could happen after round one, byes' X factors],
     "final": {"teams": [id, id], "t": [paragraphs], "champion": id, "pick": str}}
    From the semifinals on (the week after round one), the draft also needs
     "back": [paragraphs: how the last round went against the projections],
    "matchups" are that round's games, and "final" may only name teams still alive.
    The projected-vs-scored table is filled in from last week's recaps/week-N-facts.json.
    Any preview may add longer sections: "sections" (shown before the matchups) and "after" (shown after them), each
     [{"h": heading, "eyebrow": small label, "t": [paragraphs], "items": [{"b": bold lead-in, "t": text}]}] (t or items).
    The title-game preview also gets a tale-of-the-tape table, worked out from the site data.
    If Sleeper has not filled in the next round yet, the title game is taken from last week's semifinal scores.
    Records and seeds shown on the page come from the site data. Checked against Sleeper's
    bracket (DATA.bracket) when it is there, otherwise against seeds 3 v 6 and 4 v 5."""
    d = json.load(open(DATA))
    dr = json.load(open(draft_path))
    T = d["teams"]
    probs = []
    rnd = week - (d.get("playoffs") or {}).get("start", 15) + 1
    for k in ("title", "dek", "intro", "seeds", "matchups", "road", "final") + (("back",) if rnd > 1 else ()):
        if not dr.get(k):
            probs.append(f"missing {k}")
    if probs:
        fail(probs)
    if "<" in json.dumps(dr):
        probs.append("plain text only, no HTML")
    seeds = {int(k): int(v) for k, v in dr["seeds"].items()}
    P = (d.get("playoffs") or {}).get("teams", 6)
    if sorted(seeds) != list(range(1, P + 1)) or len(set(seeds.values())) != P or not all(str(v) in T for v in seeds.values()):
        probs.append(f"seeds must map 1..{P} to {P} different roster ids")
    br = [m for m in (d.get("bracket") or []) if m.get("r") == rnd and m.get("p") in (None, 1) and m.get("t1") and m.get("t2")]
    if not br and rnd == 3:  # Sleeper is slow to fill in the final: use the semifinal scores
        pts = {x["id"]: x["pts"] for w in d["weeks"] if w["week"] == week - 1 for g in w["games"] for x in g}
        semis = [m for m in (d.get("bracket") or []) if m.get("r") == 2 and m.get("p") is None and m.get("t1") in pts and m.get("t2") in pts]
        if len(semis) == 2:
            br = [dict(zip(("t1", "t2"), (max((m["t1"], m["t2"]), key=pts.get) for m in semis)))]
    if br:
        want = {frozenset((m["t1"], m["t2"])) for m in br}
    elif rnd > 1:
        fail([f"Sleeper's bracket has no round {rnd} games yet"])
    else:
        want = {frozenset((seeds.get(3), seeds.get(6))), frozenset((seeds.get(4), seeds.get(5)))}
    got = [frozenset(map(int, m.get("teams") or [])) for m in dr["matchups"]]
    if set(got) != want or len(got) != len(want):
        probs.append(f"matchups must be exactly the round {rnd} games {[sorted(x) for x in want]}" + (" (from Sleeper's bracket)" if br else " (seeds 3 v 6 and 4 v 5)"))
    for i, m in enumerate(dr["matchups"]):
        for k in ("name", "t", "x", "pick"):
            if not m.get(k):
                probs.append(f"matchup {i + 1}: missing {k}")
    alive = set().union(*want) if rnd > 1 else set(seeds.values())
    f = dr["final"]
    ft = [int(x) for x in f.get("teams") or []]
    if len(ft) != 2 or not set(ft) <= alive or int(f.get("champion", 0)) not in ft or not f.get("t") or not f.get("pick"):
        probs.append("final needs two playoff teams, a champion who is one of them, t and pick")
    if probs:
        fail(probs)
    rec = lambda i: f"{T[str(i)]['w']}-{T[str(i)]['l']}" + (f"-{T[str(i)]['t']}" if T[str(i)].get("t") else "")
    seed_of = {v: k for k, v in seeds.items()}
    side = lambda i: {"id": i, "n": T[str(i)]["name"], "r": rec(i), "s": seed_of[i]}
    back = {}
    if rnd > 1:
        ff = json.load(open(os.path.join(ROOT, "recaps", f"week-{week - 1}-facts.json")))["teams"]
        rows = []
        prev = {i for m in d.get("bracket") or [] if m.get("r") == rnd - 1 and m.get("p") is None for i in (m.get("t1"), m.get("t2"))}
        for k in sorted(seeds):
            if rnd > 2 and seeds[k] not in prev:
                continue
            t = ff[str(seeds[k])]
            rows.append({**side(seeds[k]), "proj": round(sum(x.get("proj") or 0 for x in t["starters"]), 2), "pts": t["points"],
                         "bye": not t.get("matchup"), "alive": seeds[k] in alive})
        back = {"back": dr["back"], "backRows": rows}
    for k in ("sections", "after"):
        if dr.get(k):
            if not all(x.get("h") and (x.get("t") or x.get("items")) for x in dr[k]):
                fail([f"{k}: every section needs h and either t or items"])
            back[k] = dr[k]
    if rnd == 3:
        a, b = sorted(alive, key=lambda i: seed_of[i])
        start = week - 2
        def tape(i):
            t, sc = T[str(i)], {w["week"]: x["pts"] for w in d["weeks"] for g in w["games"] for x in g if x["id"] == i}
            reg = [sc[w] for w in sc if w < start]
            pl = d["projLineups"].get(str(i)) or []
            log = [(p, n, w) for w, day in enumerate(d["starterLog"], 1) if w in sc for n, p in day.get(str(i), [])]
            p, n, w = max(log)
            return [rec(i), f"{t['pf']:,.2f}", f"{sum(reg) / len(reg):.1f}", "-".join(map(str, t["allplay"])), f"{max(sc.values()):.2f} (Wk {max(sc, key=sc.get)})",
                    f"{min(sc.values()):.2f} (Wk {min(sc, key=sc.get)})", f"{n} {p:g} (Wk {w})", f"{sc[week - 1]:.2f}", f"{pl[0]:.2f}" if pl else "n/a"]
        back["tape"] = {"a": T[str(a)]["name"], "b": T[str(b)]["name"], "rows": [list(z) for z in zip(
            ["Record", "Points", "Per game", "If everybody played everybody", "Best week", "Worst week", "Best single start", "Semifinal", f"Week {week} projection"], tape(a), tape(b))]}
    d.setdefault("previews", {})[str(week)] = {
        "week": week, "round": rnd, **back, "title": dr["title"], "dek": dr["dek"], "intro": dr["intro"],
        "seeds": [side(seeds[k]) for k in sorted(seeds)],
        "matchups": [{"name": m["name"], "a": side(min(map(int, m["teams"]), key=lambda i: seed_of[i])),
                      "b": side(max(map(int, m["teams"]), key=lambda i: seed_of[i])), "t": m["t"], "x": m["x"], "pick": m["pick"]}
                     for m in dr["matchups"]],
        "road": dr["road"],
        "final": {"a": side(ft[0]), "b": side(ft[1]), "t": f["t"], "champion": T[str(f["champion"])]["name"], "pick": f["pick"]},
        "posted": datetime.now(ZoneInfo("America/Chicago")).strftime("%Y-%m-%d")}
    json.dump(d, open(DATA, "w"), separators=(",", ":"), ensure_ascii=False)
    print(json.dumps({"previewApplied": week, "matchups": len(dr["matchups"])}))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["recap", "trades", "preview"])
    ap.add_argument("--week", type=int)
    ap.add_argument("--draft", required=True)
    a = ap.parse_args()
    recap(a.week, a.draft) if a.cmd == "recap" else preview(a.week, a.draft) if a.cmd == "preview" else trades(a.draft)
