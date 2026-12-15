"""Compile and validate the 2025 REEFSCAPE corridor graph from installed field geometry.

Uses ``frc_design_kernel.trials.corridor_compiler`` to build an obstacle-cleared navigation
graph including CORAL STATION supply nodes, REEF / NET / PROCESSOR standoffs, CAGE
approaches, and open transit lanes, then validates connectivity and clearance.

Run with Python >= 3.14 (and the 2025 season pack installed):
    python scripts/build_graph.py
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from frc_design_kernel.trials.concept_geometry import extract_polygon_obstacles, extract_season_supplies
from frc_design_kernel.trials.corridor_compiler import (
    _edge_clear,
    _point_clear,
    compile_field_graph,
    corridor_graph_to_dict,
    validate_corridor_graph,
)
from frc_design_kernel.trials.corridor_nav import BotEnvelope, CorridorGraph, NavEdge, NavNode
from game_model.geometry import season_geometry
from game_model.installed import load_installed

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "kickoff" / "scenario"
SCEN_FILES = [
    OUT / "reefscape.json",
    OUT / "solo-scenario.json",
    OUT / "scenario-reef-coral-rp.json",
    OUT / "scenario-algae-processor.json",
    OUT / "scenario-barge-solo.json",
    OUT / "scenario-barge-alliance.json",
    OUT / "scenario-coral-station.json",
]

LANE_WAYPOINTS = [
    (2.3, 2.5), (2.3, -2.5), (6.2, 2.2), (6.2, -2.2),
    (6.4, 0.0), (2.2, 0.0), (0.85, 2.0), (0.85, -2.0),
    (2.8, 3.2), (2.8, -3.2), (3.0, 1.3), (3.0, -1.3),
    (5.2, 1.8), (5.2, -1.8), (5.8, 3.0), (5.8, -3.0),
    (6.6, 2.5), (6.6, -2.5), (7.1, 1.8), (7.1, -1.8),
]


def _r(v: float) -> float:
    return round(float(v), 4)


def main() -> None:
    season = load_installed("2025")
    field = season_geometry(season)
    sup = extract_season_supplies(season, field)
    compiled = compile_field_graph(
        field,
        clearance_m=0.04,
        include_ramps=True,
        include_ceilings=True,
        supplies=sup.get("staffed_supplies", ()),
        bot_width_m=0.86,
    )

    nodes = dict(compiled.points)
    edges = list(compiled.edges)
    seen = {(e.from_id, e.to_id) if e.from_id < e.to_id else (e.to_id, e.from_id) for e in edges}
    polys = extract_polygon_obstacles(field)
    ground_polys = tuple(p for p in polys if p.z0 <= 0.65)
    boundary = tuple((float(p[0]), float(p[1])) for p in getattr(field, "boundary", ()))

    scen = json.loads((OUT / "reefscape.json").read_text(encoding="utf-8"))
    extra_pts: list[tuple[str, float, float]] = []
    for al, targets in scen["scoringTargets"].items():
        for t in targets:
            tag = (t.get("supportKey") or t.get("openingKey") or "tgt").split()[0].replace("thing.", "")
            if tag.startswith("branch") and not tag.endswith("l4"):
                continue
            for i, xy in enumerate(t.get("shootPosesXY") or [t["shootXY"]]):
                extra_pts.append((f"{al.lower()}_{tag}_{i}", float(xy[0]), float(xy[1])))
    for al, cages in scen.get("endgameTargets", {}).items():
        for c in cages:
            extra_pts.append((f"{al.lower()}_{c['key'].replace(' ', '_')}", float(c["approachXY"][0]), float(c["approachXY"][1])))
    for i, (lx, ly) in enumerate(LANE_WAYPOINTS):
        extra_pts.append((f"lane_p{i}", lx, ly))
        extra_pts.append((f"lane_n{i}", -lx, -ly))

    added_ids: list[str] = []
    for idx, (label, x, y) in enumerate(extra_pts):
        pt = (_r(x), _r(y))
        if any(math.hypot(pt[0] - n.x_m, pt[1] - n.y_m) < 0.35 for n in nodes.values()):
            continue
        if not _point_clear(pt, ground_polys, boundary, 0.34, z_high=0.65):
            continue
        nid = f"{label}_{idx}"
        reg = "east" if pt[0] >= 0 else "west"
        nodes[nid] = NavNode(nid, pt[0], pt[1], region=reg)
        added_ids.append(nid)

    all_ids = list(nodes.keys())
    for i, u in enumerate(all_ids):
        for v in all_ids[i + 1:]:
            if u not in added_ids and v not in added_ids:
                continue
            pair = (u, v) if u < v else (v, u)
            if pair in seen:
                continue
            d = math.hypot(nodes[u].x_m - nodes[v].x_m, nodes[u].y_m - nodes[v].y_m)
            if d > 3.2:
                continue
            if _edge_clear(
                (nodes[u].x_m, nodes[u].y_m),
                (nodes[v].x_m, nodes[v].y_m),
                ground_polys,
                compiled.ceiling_zones,
                (),
                boundary,
                0.34,
            ):
                seen.add(pair)
                edges.append(NavEdge(u, v))

    graph = CorridorGraph(
        nodes,
        edges,
        ceiling_zones=compiled.ceiling_zones,
        solid_polygons=compiled.solid_polygons,
    )
    for label, h in (("stowed-0.62m", 0.62), ("extended-1.40m", 1.40)):
        rep = validate_corridor_graph(graph, BotEnvelope(0.86, h, 0.05, 25.0, 4.5), margin_m=0.02)
        if not rep.valid:
            raise RuntimeError(
                f"2025 corridor graph invalid ({label}): "
                f"disconnected={rep.disconnected_nodes} blocked={rep.blocked_edges} ramp={rep.ramp_issues}"
            )

    graph_doc = corridor_graph_to_dict(graph)
    graph_doc["basis"] = (
        "Compiled from installed 2025 REEFSCAPE field geometry via corridor_compiler "
        "plus REEF/NET/PROCESSOR/CAGE standoff waypoints."
    )
    (OUT / "corridor-graph.json").write_text(json.dumps(graph_doc, indent=1) + "\n", encoding="utf-8", newline="\n")
    for sf in SCEN_FILES:
        if sf.exists():
            doc = json.loads(sf.read_text(encoding="utf-8"))
            doc["corridorGraph"] = "corridor-graph.json"
            sf.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote corridor-graph.json: {len(nodes)} nodes, {len(edges)} edges")


if __name__ == "__main__":
    main()
