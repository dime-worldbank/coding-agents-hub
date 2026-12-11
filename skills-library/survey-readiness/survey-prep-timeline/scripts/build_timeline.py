#!/usr/bin/env python3
"""Schedule survey preparation steps backward from the start of data collection, or forward from a date.

Usage: python build_timeline.py plan.json [--mode backward|forward] [--md schedule.md]
                                [--today YYYY-MM-DD] [--allow-unconfirmed]

plan.json:
{"anchor_step": "P28", "anchor_date": "2027-06-01", "from_date": "2026-12-10",
 "steps": [{"id": "P01", "name": "...", "owner": "...", "weeks": 4, "after": ["P00"],
            "done": false, "done_date": "2026-10-01", "field": false}],
 "blackouts": [{"name": "Rainy season", "from": "2027-01-10", "to": "2027-03-20"}]}

Date arithmetic only. Prints a Markdown table (and writes it with --md).
Durations come from the team. A step whose "weeks" is missing or null is unconfirmed:
the script stops and lists such steps. --allow-unconfirmed schedules them as 0 weeks
and marks them, for a labelled draft only.
backward: latest start and end of each step so data collection starts on anchor_date,
          and the shortfall if today is too late. Steps after the anchor run forward from it.
forward:  earliest start and end from from_date, and the earliest possible start of data collection.
Both modes print the critical path (the longest chain of durations leading to the anchor).
"""
import sys
import json
from datetime import date, timedelta
from pathlib import Path


def d(s):
    return date.fromisoformat(s) if s else None


def topo(steps):
    order, seen, tmp = [], set(), set()
    byid = {s["id"]: s for s in steps}
    if len(byid) != len(steps):
        raise SystemExit("Duplicate step ids in plan")

    def visit(i):
        if i in seen:
            return
        if i in tmp:
            raise SystemExit(f"Circular dependency at {i}")
        tmp.add(i)
        for p in byid[i].get("after", []):
            if p not in byid:
                raise SystemExit(f"Step {i} comes after unknown step {p}")
            visit(p)
        tmp.discard(i)
        seen.add(i)
        order.append(i)
    for s in steps:
        visit(s["id"])
    return order, byid


def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def weeks_of(s):
    return s["weeks"] if is_num(s.get("weeks")) else 0


def unconfirmed(order, byid, anchor):
    return [i for i in order if i != anchor and not byid[i].get("done") and not is_num(byid[i].get("weeks"))]


def descendants(succ, root):
    out, stack = set(), [root]
    while stack:
        for n in succ[stack.pop()]:
            if n not in out:
                out.add(n)
                stack.append(n)
    return out


def critical_path(order, byid, anchor):
    dist, prev = {}, {}
    for i in order:
        s = byid[i]
        w = 0 if s.get("done") else weeks_of(s)
        best, bp = 0, None
        for p in s.get("after", []):
            if bp is None or dist[p] > best:
                best, bp = dist[p], p
        dist[i], prev[i] = w + best, bp
    path, cur = [], anchor
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    return [p for p in reversed(path) if not byid[p].get("done")], dist[anchor]


def schedule(plan, mode, today):
    steps = plan["steps"]
    order, byid = topo(steps)
    succ = {i: [] for i in byid}
    for s in steps:
        for p in s.get("after", []):
            succ[p].append(s["id"])
    anchor = plan.get("anchor_step") or order[-1]
    if anchor not in byid:
        raise SystemExit(f"anchor_step {anchor} is not a step")
    post = descendants(succ, anchor)
    out = {}
    if mode == "backward":
        if not plan.get("anchor_date"):
            raise SystemExit("Backward mode needs anchor_date")
        end_by = d(plan["anchor_date"])
        for i in reversed(order):
            if i in post:
                continue
            s = byid[i]
            if i == anchor:
                out[i] = {"start": end_by, "end": end_by}
                continue
            nxt = [out[x]["start"] for x in succ[i] if x in out]
            fin = min(nxt) if nxt else end_by
            out[i] = {"end": fin, "start": fin - timedelta(weeks=weeks_of(s))}
        for i in order:
            if i in post:
                prev = [out[p]["end"] for p in byid[i].get("after", []) if p in out]
                st = max(prev + [end_by])
                out[i] = {"start": st, "end": st + timedelta(weeks=weeks_of(byid[i]))}
        for i in order:
            if byid[i].get("done") and byid[i].get("done_date"):
                out[i] = {"start": d(byid[i]["done_date"]), "end": d(byid[i]["done_date"])}
    else:
        base = d(plan.get("from_date")) or today
        for i in order:
            s = byid[i]
            if s.get("done"):
                e = d(s.get("done_date")) or base
                out[i] = {"start": e, "end": e}
                continue
            prev = [out[p]["end"] for p in s.get("after", [])]
            st = max(prev + [base])
            out[i] = {"start": st, "end": st + timedelta(weeks=weeks_of(s))}
        out[anchor]["start"] = out[anchor]["end"] = max([out[p]["end"] for p in byid[anchor].get("after", [])] + [base])
    return order, byid, out, anchor, post


def flags(plan, order, byid, out, anchor, post, mode, today, missing, crit):
    notes = {i: [] for i in order}
    for i in order:
        s = byid[i]
        if not s.get("owner"):
            notes[i].append("no owner")
        if s.get("done"):
            notes[i].append("done")
            continue
        if i in missing:
            notes[i].append("duration unconfirmed, counted as 0")
        if i in crit:
            notes[i].append("critical path")
        if mode == "backward" and i not in post and out[i]["start"] < today and i != anchor:
            notes[i].append(f"latest start is {(today - out[i]['start']).days} days before today")
        for b in plan.get("blackouts", []):
            if (s.get("field") or i == anchor) and out[i]["start"] <= d(b["to"]) and out[i]["end"] >= d(b["from"]):
                notes[i].append(f"overlaps {b['name']}")
    return notes


def main(path, mode, md, today, allow):
    plan = json.load(open(path))
    order, byid = topo(plan["steps"])
    anchor = plan.get("anchor_step") or order[-1]
    missing = unconfirmed(order, byid, anchor)
    if missing and not allow:
        names = "; ".join(f"{i} {byid[i]['name']}" for i in missing)
        raise SystemExit("Unconfirmed durations (weeks missing or null). Ask the team for these, "
                         "then rerun. Use --allow-unconfirmed only for a labelled draft.\n" + names)
    order, byid, out, anchor, post = schedule(plan, mode, today)
    path_ids, path_weeks = critical_path(order, byid, anchor)
    notes = flags(plan, order, byid, out, anchor, post, mode, today, missing, set(path_ids))
    draft = " DRAFT: includes unconfirmed durations counted as 0 weeks." if missing else ""
    if mode == "backward":
        live = [i for i in order if not byid[i].get("done") and i not in post]
        if live:
            first = min(out[i]["start"] for i in live)
            short = (today - first).days
            head = (f"# Backward plan. Data collection starts {plan['anchor_date']}. Earliest step must start {first}"
                    + (f", which is {short} days before today ({today}): the plan does not fit by about {short // 7} weeks"
                       if short > 0 else f" ({(first - today).days} days from today)"))
        else:
            head = f"# Backward plan. Data collection starts {plan['anchor_date']}. All steps before it are done."
        print(head + "." + draft)
    else:
        print(f"# Forward plan from {plan.get('from_date') or today}. Earliest possible start of data collection: {out[anchor]['start']}." + draft)
        if plan.get("anchor_date"):
            gap = (d(plan["anchor_date"]) - out[anchor]["start"]).days
            print(f"# Target {plan['anchor_date']}: " + (f"{gap} days of slack" if gap >= 0 else f"{-gap} days too late"))
    print(f"# Critical path ({path_weeks:g} weeks of work): " + " > ".join(path_ids))
    head = ["ID", "Step", "Owner", "Weeks", "Start", "End", "Notes"]
    table = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for i in sorted(order, key=lambda k: (out[k]["start"], out[k]["end"])):
        s = byid[i]
        row = [i, s["name"], s.get("owner", ""), s.get("weeks", ""), out[i]["start"], out[i]["end"], "; ".join(notes[i])]
        table.append("| " + " | ".join("" if x is None else str(x).replace("|", "/") for x in row) + " |")
    print("\n".join(table))
    if md:
        Path(md).write_text("\n".join(table) + "\n", encoding="utf-8")
        print(f"Wrote {md}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    a = sys.argv
    get = lambda k, dv=None: a[a.index(k) + 1] if k in a else dv
    main(a[1], get("--mode", "backward"), get("--md"), d(get("--today")) or date.today(), "--allow-unconfirmed" in a)
