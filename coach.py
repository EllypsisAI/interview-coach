"""Picks questions, keeps time and remembers results. The AI does the talking and the judging."""
import argparse, datetime as dt, json, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
LEVELS, LIMIT = [1, 1, 2, 2, 3, 3], 300
BREAK = 60  # one answer never uses more than this many seconds, so a slow phone or a pause does not end the interview
SESSION, PROGRESS = P("interviews", "session.json"), P("interviews", "progress.json")
now = lambda: dt.datetime.now().timestamp()

def load(path, default=None):
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else default

def dump(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(data, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

def pick(topics, progress, rnd=random):
    """Up to three weak topics first, then topics not tried yet, then the rest (oldest first)."""
    last = {}
    for r in progress:
        last[r["topic"]] = r
    weak = [t for t in topics if last.get(t["id"], {}).get("verdict") in ("wrong", "partial")]
    new = [t for t in topics if t["id"] not in last]
    rest = sorted((t for t in topics if last.get(t["id"], {}).get("verdict") == "right"),
                  key=lambda t: last[t["id"]]["when"])
    rnd.shuffle(weak); rnd.shuffle(new)
    order = (weak[:3] + new + rest + weak[3:])[: len(LEVELS)]
    rnd.shuffle(order)
    seen = {(r["topic"], r["question"]) for r in progress}
    asked, plan = set(), []
    for n, level in enumerate(LEVELS):
        t = order[n % len(order)]
        qs = [i for i, q in enumerate(t["questions"]) if (t["id"], i) not in asked]
        if not qs:
            break
        # closest level first, then questions not asked before
        i = min(qs, key=lambda i: (abs(t["questions"][i]["level"] - level), (t["id"], t["questions"][i]["q"]) in seen))
        asked.add((t["id"], i))
        plan.append([t["id"], i])
    level = {t["id"]: [q["level"] for q in t["questions"]] for t in topics}
    return sorted(plan, key=lambda p: level[p[0]][p[1]])

def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="do", required=True)
    s = sub.add_parser("start"); s.add_argument("--topic")
    sub.add_parser("next"); sub.add_parser("review"); sub.add_parser("status")
    s = sub.add_parser("save"); s.add_argument("file")
    a = ap.parse_args()
    bank = load(P("knowledge", "bank.json"))["topics"]
    by, progress = {t["id"]: t for t in bank}, load(PROGRESS, [])

    if a.do == "start":
        topics = [t for t in bank if not a.topic or a.topic in t["id"]]
        if not topics:
            raise SystemExit("No such topic. Topics: " + ", ".join(by))
        ses = {"last": now(), "used": 0, "i": 0, "plan": pick(topics, progress)}
        dump(SESSION, ses); show(ses, by); return
    if a.do == "status":
        last = {r["topic"]: r["verdict"] for r in progress}
        for t in bank:
            print(f"{last.get(t['id'], 'not tried'):10} {t['topic']}")
        return
    ses = load(SESSION)
    if not ses:
        raise SystemExit("No interview is running. Run: python3 coach.py start")
    if a.do == "next":
        ses["used"] += min(now() - ses["last"], BREAK); ses["last"] = now(); ses["i"] += 1
        if ses["i"] >= len(ses["plan"]) or ses["used"] >= LIMIT:
            ses["plan"] = ses["plan"][: ses["i"]]
            dump(SESSION, ses); print("DONE. Run: python3 coach.py review"); return
        dump(SESSION, ses); show(ses, by); return
    asked = ses["plan"][: ses["i"] + 1]
    if a.do == "review":
        for n, (tid, i) in enumerate(asked, 1):
            q = by[tid]["questions"][i]
            print(f"\n{n}. {q['q']}\n   Topic: {by[tid]['topic']} (knowledge/notes/{tid}.md)\n   Key ideas: " + " | ".join(q["must"]) +
                  f"\n   Model answer: {q['answer']}\n   Review: {link(by[tid], q['t'])}")
        return
    results = load(a.file)
    if len(results) > len(asked):
        raise SystemExit(f"{len(results)} results for {len(asked)} questions asked.")
    bad = [r["verdict"] for r in results if r["verdict"] not in ("right", "partial", "wrong")]
    if bad:
        raise SystemExit(f"Unknown verdict: {bad}")
    day = dt.datetime.now(); name = P("interviews", day.strftime("%Y-%m-%d_%H%M") + ".md")
    mins = ses["used"] / 60
    out = [f"# Interview, {day:%d %B %Y, %H:%M}", f"\nLength: {mins:.1f} minutes, long pauses not counted. Questions: {len(results)}.\n"]
    for n, ((tid, i), r) in enumerate(zip(asked, results), 1):
        q = by[tid]["questions"][i]
        out.append(f"## {n}. {q['q']}\n\n**Answer:** {r['answer']}\n\n**Verdict:** {r['verdict']}. {r['comment']}\n\n"
                   f"**Review:** {link(by[tid], q['t'])}\n")
        progress.append({"topic": tid, "question": q["q"], "verdict": r["verdict"], "when": day.isoformat(timespec="seconds")})
    open(name, "w", encoding="utf-8").write("\n".join(out)); dump(PROGRESS, progress); os.remove(SESSION)
    print("Saved", os.path.relpath(name, HERE))

def show(ses, by):
    tid, i = ses["plan"][ses["i"]]
    print(f"Question {ses['i'] + 1} of {len(ses['plan'])} ({int(ses['used'])} seconds used of {LIMIT}):\n{by[tid]['questions'][i]['q']}")

def link(t, clock):
    s = 0
    for part in clock.split(":"):
        s = s * 60 + int(part)
    return f"{t['title']}, {clock}: https://www.youtube.com/watch?v={t['video']}&t={s}s"

if __name__ == "__main__":
    main()
