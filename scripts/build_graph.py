"""Build a corridor graph for the project's 2025 scenario (Agent FRC 0.175.0; unchanged for 0.176.0).

The seeded graph has 9 nodes and 12 edges, so robots spend most of a match driving between
a few far-apart nodes. This graph puts a node at every target pose the scenario uses (the
seeded shoot poses and CAGE approaches), at both CORAL STATIONS, at the start poses and on
a few open lanes, then joins every pair of nodes up to PREMISES["maxEdgeM"] apart whose
segment stays PREMISES["robotClearanceM"] clear of the field's static obstacles.

Run with the prepared game runtime's Python, after build_scenario.py:
    <runtime python> scripts/build_graph.py
Writes kickoff/scenario/corridor-graph.json and points reefscape.json at it.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from frc_design_kernel.trials.concept_field import extract_static_obstacles
from frc_design_kernel.trials.concept_geometry import extract_season_supplies
from game_model.geometry import season_geometry
from game_model.installed import load_installed

ROOT = Path(__file__).resolve().parents[1]
SCEN = ROOT / "kickoff" / "scenario" / "reefscape.json"

PREMISES = {
    "robotClearanceM": 0.45,  # corridor edge clearance from a static obstacle
    "maxEdgeM": 3.0,  # longest edge; shorter edges keep route planning cheap
    "stationStandoffM": 0.9,  # node this far inside the field from a CORAL STATION drop
    "lanes": [(2.4, 2.6), (2.4, -2.6), (6.3, 2.4), (6.3, -2.4), (6.6, 0.0), (2.2, 0.0), (0.0, 3.2), (0.0, -3.2)],
}
FIELD_X, FIELD_Y = 8.7742, 4.0259


def _r(v):
    return round(float(v), 3)


def main():
    scenario = json.loads(SCEN.read_text(encoding="utf-8"))
    season = load_installed("2025")
    field = season_geometry(season)
    obstacles = extract_static_obstacles(field, bounds_xy=(-FIELD_X, FIELD_X, -FIELD_Y, FIELD_Y))

    pts: dict[tuple[float, float], str] = {}

    def add(name, x, y):
        key = (_r(x), _r(y))
        if all(math.hypot(key[0] - k[0], key[1] - k[1]) > 0.25 for k in pts):
            pts[key] = f"{name}_{len(pts)}"

    for al, targets in scenario["scoringTargets"].items():
        for t in targets:
            for i, xy in enumerate(t.get("shootPosesXY") or [t["shootXY"]]):
                add(f"{al.lower()}_{(t.get('supportKey') or t.get('openingKey')).split()[0][6:]}_{i}", *xy)
    for al, cages in scenario.get("endgameTargets", {}).items():
        for c in cages:
            add(f"{al.lower()}_{c['key'].split()[0][6:]}_{c['key'].split()[-1]}", *c["approachXY"])
    for s in extract_season_supplies(season, field)["staffed_supplies"]:
        x, y, _ = s.drop_xyz
        add(f"station_{s.supply_id}", x - math.copysign(PREMISES["stationStandoffM"], x), y - math.copysign(PREMISES["stationStandoffM"] * 0.6, y))
    for r in scenario["robots"]:
        add(f"start_{r['id']}", *r["startXY"])
    for i, (lx, ly) in enumerate(PREMISES["lanes"]):
        add(f"lane_p{i}", lx, ly)
        add(f"lane_n{i}", -lx, -ly)

    def clear_point(x, y):
        return all(math.hypot(x - o.x_m, y - o.y_m) >= o.radius_m + 0.05 for o in obstacles)

    nodes = [{"id": n, "x_m": x, "y_m": y} for (x, y), n in pts.items() if clear_point(x, y)]
    dropped = [n for (x, y), n in pts.items() if not clear_point(x, y)]

    def clear(a, b):
        ax, ay, bx, by = a["x_m"], a["y_m"], b["x_m"], b["y_m"]
        dx, dy = bx - ax, by - ay
        l2 = dx * dx + dy * dy or 1e-9
        for o in obstacles:
            t = max(0.0, min(1.0, ((o.x_m - ax) * dx + (o.y_m - ay) * dy) / l2))
            if math.hypot(ax + t * dx - o.x_m, ay + t * dy - o.y_m) < o.radius_m + PREMISES["robotClearanceM"]:
                return False
        return True

    edges = [{"from": a["id"], "to": b["id"]} for i, a in enumerate(nodes) for b in nodes[i + 1:]
             if math.hypot(a["x_m"] - b["x_m"], a["y_m"] - b["y_m"]) <= PREMISES["maxEdgeM"] and clear(a, b)]
    adj = {n["id"]: set() for n in nodes}
    for e in edges:
        adj[e["from"]].add(e["to"])
        adj[e["to"]].add(e["from"])
    seen, stack = set(), [nodes[0]["id"]]
    while stack:
        x = stack.pop()
        if x not in seen:
            seen.add(x)
            stack.extend(adj[x] - seen)
    if len(seen) != len(nodes):
        raise SystemExit(f"corridor graph is disconnected: {sorted(set(adj) - seen)}")

    out = SCEN.parent / "corridor-graph.json"
    out.write_text(json.dumps({"nodes": nodes, "edges": edges}, indent=1) + "\n", encoding="utf-8", newline="\n")
    scenario["corridorGraph"] = "corridor-graph.json"
    scenario.setdefault("projectPremises", {})["graph"] = PREMISES
    SCEN.write_text(json.dumps(scenario, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(nodes)} nodes, {len(edges)} edges; dropped inside obstacles: {dropped}")


if __name__ == "__main__":
    main()
