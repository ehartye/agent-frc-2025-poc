"""Extend the seeded 2025 starter scenario so robots that place CORAL can score.

Agent FRC 0.174.0 seeds a 2025 scenario whose only scoring targets are the
PROCESSOR openings (ranged), while every seeded bot places CORAL, so a seeded
match ends 0-0. The seeder adds place targets only for a season with no
openings. This script keeps the seeded bots, behaviors, stock, staffed supplies
and preloads, and adds what is missing, all from native field geometry:

- REEF place targets: one per L2-L4 BRANCH copy, plus the TROUGH (L1).
- The NET as a place target for ALGAE; the PROCESSOR kept, restricted to ALGAE.
- CAGE approaches moved off the BARGE centre line onto the alliance's own side.
- A corridor graph with a node at each REEF face, station, cage, NET and lane.
- A regional qualification event in place of the seeded district championship.

Only standoff distances, lanes and target priorities are project premises
(PREMISES). Run with the prepared game runtime's Python:
    <runtime python> scripts/extend_scenario.py
Writes kickoff/scenario/reefscape.json, kickoff/scenario/corridor-graph.json and
the repaired cast under kickoff/cast/.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from frc_design_kernel.trials.concept_field import extract_static_obstacles
from game_model.geometry import season_geometry
from game_model.installed import load_installed

ROOT = Path(__file__).resolve().parents[1]
SEEDED = ROOT / "kickoff" / "seeded-cast"
OUT = ROOT / "kickoff" / "scenario"

PREMISES = {
    "reefStandoffM": 1.40,  # robot centre to REEF centre when placing
    "processorStandoffM": 0.75,
    "bargeStandoffM": 0.80,  # robot centre to the BARGE centre line (NET placement, CAGE approach)
    "robotClearanceM": 0.45,
    "maxEdgeM": 3.0,
    "lanes": [(2.4, 2.6), (2.4, -2.6), (6.3, 2.4), (6.3, -2.4), (6.6, 0.0), (2.2, 0.0)],
    "priorities": {"l4": 4.0, "l3": 3.0, "l2": 2.0, "l1": 1.0, "net": 2.5, "processor": 2.0},
}
FIELD_X, FIELD_Y = 8.7742, 4.0259


def _r(v, n=3):
    return round(float(v), n)


def _bbox(item):
    pieces = list(item.pieces) or [p for c in item.configurations for p in c.pieces]
    xs = [pt[0] for p in pieces for pt in p.plan]
    ys = [pt[1] for p in pieces for pt in p.plan]
    zs = [z for p in pieces for z in p.band if z is not None]
    return min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)


def _centre(item):
    x0, x1, y0, y1, z0, z1 = _bbox(item)
    return (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2


CAST = ROOT / "kickoff" / "cast"
# Premise for the added endgame module: start for a CAGE with 16 s left (the module default)
# and value a climb at a DEEP CAGE's 12 points against a 4-point CORAL cycle.
ENDGAME = {"module": "endgame_climb", "priority": 5.0,
           "params": {"start_remaining_s": 16.0, "expected_points": 12.0, "cycle_points": 4.0}}


def _write(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


def fix_cast(copies: list[str]) -> dict[str, bool]:
    """Copy the seeded behaviors, alliances and partner sets into kickoff/cast with two repairs.

    1. The seeded stock selectors name bare zones ("zone.reef-zone"), but the kernel tags stock
       with native copy keys ("zone.reef-zone blue 1"), so seeded collect_stock never finds a
       piece. They also omit zone.alliance-side-beyond-barge, where the native season stages
       every CORAL mark and both CORAL STATION feeds. Name every copy of each seeded zone, with
       that zone's own policy, plus that one; the kernel drops the opponent's copies itself.
    2. No seeded behavior has an endgame module, so a bot's endgame block never runs. Each
       scoring behavior gets a climbing copy for bots with an endgame block; bots without one
       (the kit workhorse) keep the original, since the module needs a climber.
    3. The seeded strong cycler's back intake takes REEF ALGAE in passing (seen in the frames), but
       its ALGAE output releases at most 1.867 m, under the NET (1.93 m), and the PROCESSOR
       takes only ranged shots. Holding a piece it cannot score, and with no way to eject it,
       the robot stops for the rest of the match. The repaired copy releases ALGAE up to 2.10 m.
    Returns which seeded bots can climb.
    """
    climbs = {}
    for bot in (SEEDED / "bots").glob("*.json"):
        climbs[bot.name] = "endgame" in json.loads(bot.read_text(encoding="utf-8"))
    for beh in (SEEDED / "behaviors").glob("*.json"):
        data = json.loads(beh.read_text(encoding="utf-8"))
        if "stock_selector" in data:
            # Expand each bare zone to its copy keys, keeping that zone's own policy (the lane
            # cyclers weight one zone 3.0 and the rest 1.0); the added CORAL zone takes the
            # behavior's lowest priority.
            areas = data["stock_selector"]["areas"]
            floor = min(v["priority"] for v in areas.values())
            policy = dict(areas)
            policy.setdefault("zone.alliance-side-beyond-barge", {"priority": floor, "max_route_m": 28.0})
            data["stock_selector"]["areas"] = {k: dict(policy[k.split()[0]]) for k in copies}
        _write(CAST / "behaviors" / beh.name, data)
        if any(b["module"] == "score_target" for b in data["behaviors"]):
            climb = dict(data, label=data["label"] + " + CAGE climb", behaviors=data["behaviors"] + [ENDGAME])
            _write(CAST / "behaviors" / beh.name.replace(".json", "-climb.json"), climb)
    strong = json.loads((SEEDED / "bots" / "strong-cycler.json").read_text(encoding="utf-8"))
    strong["body"]["maxHeight"].update(value=2.15, basis="Project repair: reach over the NET (1.93 m)")
    algae_out = next(o for o in strong["outputs"] if "algae" in o["pieces"])
    algae_out["place"]["releaseHeight"].update(max=2.10, basis="Project repair: release ALGAE over the NET (1.93 m)")
    _write(CAST / "bots" / "strong-cycler.json", strong)
    for folder, key in (("alliances", "members"), ("partners", "slots")):
        for src in (SEEDED / folder).glob("*.json"):
            data = json.loads(src.read_text(encoding="utf-8"))
            members = data[key].values() if isinstance(data[key], dict) else data[key]
            for m in members:
                m["bot"], m["behavior"] = cast_paths(m["bot"], m["behavior"], climbs, "../..")
            _write(CAST / folder / src.name, data)
    return climbs


def cast_paths(bot: str, behavior: str, climbs: dict[str, bool], up: str) -> tuple[str, str]:
    """Point a seeded member at the seeded bot and the repaired (climbing, if it can) behavior."""
    bot_name, beh_name = Path(bot).name, Path(behavior).name
    climb_name = beh_name.replace(".json", "-climb.json")
    if climbs.get(bot_name) and (CAST / "behaviors" / climb_name).exists():
        beh_name = climb_name
    beh_up = "../cast" if up == ".." else ".."
    bot_path = f"{beh_up}/bots/{bot_name}" if (CAST / "bots" / bot_name).exists() else f"{up}/seeded-cast/bots/{bot_name}"
    return bot_path, f"{beh_up}/behaviors/{beh_name}"


def build():
    seeded = json.loads((SEEDED / "scenario.json").read_text(encoding="utf-8"))
    season = load_installed("2025")
    field = season_geometry(season)
    items: dict[tuple[str, str], list] = {}
    for it in field.items:
        items.setdefault((it.of, getattr(it.alliance, "name", str(it.alliance)).lower()), []).append(it)
    obstacles = extract_static_obstacles(field, bounds_xy=(-FIELD_X, FIELD_X, -FIELD_Y, FIELD_Y))

    nodes, scoring, endgame = [], {}, {}
    for side in ("blue", "red"):
        al = side.upper()
        rx, ry, _ = _centre(items[("thing.reef-base", side)][0])
        sgn = 1.0 if rx > 0 else -1.0  # which half of the field this alliance's REEF is on
        poses = {}
        for face in range(6):
            pts = [_centre(next(i for i in items[("thing.branch-l2", side)] if i.copy == 2 * face + k))[:2] for k in (1, 2)]
            mx, my = (pts[0][0] + pts[1][0]) / 2 - rx, (pts[0][1] + pts[1][1]) / 2 - ry
            n = math.hypot(mx, my)
            poses[face] = (_r(rx + PREMISES["reefStandoffM"] * mx / n), _r(ry + PREMISES["reefStandoffM"] * my / n))
            nodes.append({"id": f"{side}_reef_f{face}", "x_m": poses[face][0], "y_m": poses[face][1]})
        targets = []
        for level in (4, 3, 2):
            for br in sorted(items[(f"thing.branch-l{level}", side)], key=lambda i: i.copy):
                cx, cy, cz = _centre(br)
                targets.append({
                    "id": f"{side}-l{level}-{br.copy}", "mode": "place",
                    "supportKey": f"thing.branch-l{level} {side} {br.copy}",
                    "centerXYZ": [_r(cx), _r(cy), _r(cz)], "shootXY": list(poses[(br.copy - 1) // 2]),
                    "pieceKinds": ["piece.coral"], "maxPieces": 1, "afterScore": "rest",
                    "priority": PREMISES["priorities"][f"l{level}"],
                })
        tz1 = _bbox(items[("thing.trough", side)][0])[5]
        targets.append({
            "id": f"{side}-l1", "mode": "place", "supportKey": f"thing.trough {side} 1",
            "centerXYZ": [_r(rx), _r(ry), _r(tz1)], "shootPosesXY": [list(p) for p in poses.values()],
            "pieceKinds": ["piece.coral"], "afterScore": "rest", "priority": PREMISES["priorities"]["l1"],
        })
        proc = dict(seeded["scoringTargets"][al])
        ox, oy = proc["centerXYZ"][:2]
        proc_pose = (_r(ox), _r(oy - math.copysign(PREMISES["processorStandoffM"], oy)))
        proc.update({"id": f"{side}-processor", "mode": "ranged", "shootXY": list(proc_pose),
                     "pieceKinds": ["piece.algae"], "afterScore": "leave",
                     "priority": PREMISES["priorities"]["processor"]})
        targets.append(proc)
        nodes.append({"id": f"{side}_processor", "x_m": proc_pose[0], "y_m": proc_pose[1]})
        nx, ny, nz = _centre(items[("thing.net", side)][0])
        net_pose = (_r(sgn * PREMISES["bargeStandoffM"]), _r(ny))
        targets.append({
            "id": f"{side}-net", "mode": "place", "supportKey": f"thing.net {side} 1",
            "centerXYZ": [_r(nx), _r(ny), _r(nz)], "shootXY": list(net_pose),
            "pieceKinds": ["piece.algae"], "afterScore": "rest", "priority": PREMISES["priorities"]["net"],
        })
        nodes.append({"id": f"{side}_net", "x_m": net_pose[0], "y_m": net_pose[1]})
        scoring[al] = targets
        cages = []
        for cage in seeded["endgameTargets"][al]:
            c = dict(cage)
            c["approachXY"] = [_r(sgn * PREMISES["bargeStandoffM"]), cage["approachXY"][1]]
            cages.append(c)
            nodes.append({"id": f"{side}_cage{cage['key'].split()[-1]}", "x_m": c["approachXY"][0], "y_m": c["approachXY"][1]})
        endgame[al] = cages
        for st in items[("thing.coral-station", side)]:
            x0, x1, y0, y1, _, _ = _bbox(st)
            sx, sy = (x0 + x1) / 2, (y0 + y1) / 2
            nodes.append({"id": f"{side}_station{st.copy}", "x_m": _r(sx - sgn * 1.35), "y_m": _r(sy - math.copysign(0.9, sy))})
        for i, (lx, ly) in enumerate(PREMISES["lanes"]):
            nodes.append({"id": f"{side}_lane{i}", "x_m": _r(sgn * lx), "y_m": _r(sgn * ly)})
    for r in seeded["robots"]:
        nodes.append({"id": f"start_{r['id']}", "x_m": _r(r["startXY"][0] + math.copysign(0.2, r["startXY"][0])), "y_m": r["startXY"][1]})
    for i, y in enumerate((3.2, -3.2)):
        nodes.append({"id": f"mid{i}", "x_m": 0.0, "y_m": y})

    def clear(a, b):
        ax, ay, bx, by = a["x_m"], a["y_m"], b["x_m"], b["y_m"]
        dx, dy = bx - ax, by - ay
        L2 = dx * dx + dy * dy or 1e-9
        for o in obstacles:
            t = max(0.0, min(1.0, ((o.x_m - ax) * dx + (o.y_m - ay) * dy) / L2))
            if math.hypot(ax + t * dx - o.x_m, ay + t * dy - o.y_m) < o.radius_m + PREMISES["robotClearanceM"]:
                return False
        return True

    edges = [{"from": a["id"], "to": b["id"]}
             for i, a in enumerate(nodes) for b in nodes[i + 1:]
             if math.hypot(a["x_m"] - b["x_m"], a["y_m"] - b["y_m"]) <= PREMISES["maxEdgeM"] and clear(a, b)]
    adj = {n["id"]: set() for n in nodes}
    for e in edges:
        adj[e["from"]].add(e["to"]); adj[e["to"]].add(e["from"])
    seen, stack = set(), [nodes[0]["id"]]
    while stack:
        x = stack.pop()
        if x not in seen:
            seen.add(x); stack.extend(adj[x] - seen)
    if len(seen) != len(nodes):
        raise SystemExit(f"corridor graph is disconnected: {sorted(set(adj) - seen)}")

    scenario = dict(seeded)
    scenario.update({
        "id": "reefscape-2025-regional",
        "title": "REEFSCAPE 2025 regional qualification match",
        "scope": "Seeded starter scenario plus REEF, NET and PROCESSOR targets from native geometry",
        "corridorGraph": "corridor-graph.json",
        "matchLevel": "QUALIFICATION",
        "physicalEvents": ["event.other"],
        "scoringTargets": scoring,
        "endgameTargets": endgame,
        "projectPremises": PREMISES,
        "robots": [dict(r) for r in seeded["robots"]],
    })
    zones = set(seeded["nativeAreas"]) | {"zone.alliance-side-beyond-barge"}
    copies = sorted({f"{it.of} {getattr(it.alliance, 'name', 'none').lower()} {it.copy}"
                     for it in field.items if it.of in zones})
    scenario["nativeAreas"] = copies
    climbs = fix_cast(copies)
    for r in scenario["robots"]:
        r["bot"], r["behavior"] = cast_paths(r["bot"], r["behavior"], climbs, "..")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "corridor-graph.json").write_text(json.dumps({"nodes": nodes, "edges": edges}, indent=1) + "\n", encoding="utf-8", newline="\n")
    (OUT / "reefscape.json").write_text(json.dumps(scenario, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(nodes)} nodes, {len(edges)} edges, {sum(len(v) for v in scoring.values())} scoring targets")


if __name__ == "__main__":
    build()
