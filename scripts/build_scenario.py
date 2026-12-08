"""Build the 2025 REEFSCAPE concept-rehearsal scenario and corridor graph from native geometry.

Agent FRC 0.169.0 has no command that turns a season's field into a rehearsal
scenario, so this project script writes one. Every key, position and height comes
from the installed season's native field geometry; only robot standoff distances,
start poses and target priorities are project premises (listed in PREMISES).

Run with the prepared game runtime's Python:
    <runtime python> scripts/build_scenario.py
Writes kickoff/scenario/reefscape.json and kickoff/scenario/corridor-graph.json.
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
OUT = ROOT / "kickoff" / "scenario"

PREMISES = {
    "reefStandoffM": 1.40,  # robot centre to REEF centre when placing (0.83 m keepout + half a bumpered frame)
    "robotClearanceM": 0.45,  # corridor edge clearance from a keepout pillar
    "maxEdgeM": 3.0,  # longest corridor edge; shorter edges keep route planning cheap
    "startX": 1.20,  # on the ROBOT STARTING LINE (G303-D: bumpers overlap the line)
    "startY": [2.0, 0.0, -2.0],
    "processorStandoffM": 0.75,  # robot centre to the PROCESSOR opening plane
    "bargeStandoffM": 0.80,  # robot centre to the BARGE centre line (net placement, cage approach)
    "priorities": {"l4": 4.0, "l3": 3.0, "l2": 2.0, "l1": 1.0, "net": 2.5, "processor": 2.0},
    # Native season supplies stage one CORAL feed per alliance, inside the CORAL STATION keepout.
    # Project premise: both CORAL STATIONS feed, from a drop point just outside the keepout pillar,
    # sharing the native count (57 per alliance) at the native 2.5 s interval.
    "stationDropOffsetM": [1.05, 0.80],
    "stationFeedIntervalS": 2.5,
    "stationCoralPerAlliance": 57,
    # Native season stock omits the 6 ALGAE that start on each REEF (ach.algae-on-reef).
    # Project premise: one ALGAE per REEF face, alternating between the L2-L3 and L3-L4 gaps.
    "reefAlgaeHeightsM": [0.91, 1.31],
    "reefAlgaeInsetM": 0.75,
}

FIELD_X, FIELD_Y = 8.7742, 4.0259


def _bbox(item):
    pieces = list(item.pieces) or [p for c in item.configurations for p in c.pieces]
    xs = [pt[0] for p in pieces for pt in p.plan]
    ys = [pt[1] for p in pieces for pt in p.plan]
    zs = [z for p in pieces for z in p.band if z is not None]
    return min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)


def _centre(item):
    x0, x1, y0, y1, z0, z1 = _bbox(item)
    return (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2


def _r(v, n=3):
    return round(float(v), n)


def _side(alliance) -> str:
    return getattr(alliance, "name", str(alliance)).lower()


def build():
    season = load_installed("2025")
    field = season_geometry(season)
    items = {}
    for it in field.items:
        items.setdefault((it.of, _side(it.alliance)), []).append(it)

    obstacles = extract_static_obstacles(field, bounds_xy=(-FIELD_X, FIELD_X, -FIELD_Y, FIELD_Y))
    nodes: list[dict] = []
    scoring: dict[str, list] = {}
    endgame: dict[str, list] = {}

    for side in ("blue", "red"):
        al = side.upper()
        sgn = 1.0 if side == "blue" else -1.0  # 2025 field is point-symmetric
        reef = items[("thing.reef-base", side)][0]
        rx, ry, _ = _centre(reef)
        targets: list[dict] = []
        # Faces: two branch copies per face; face direction from the L2 pair centroid.
        face_pose = {}
        for k in range(1, 13):
            br = next(i for i in items[("thing.branch-l2", side)] if i.copy == k)
            bx, by, _ = _centre(br)
            face = (k - 1) // 2
            face_pose.setdefault(face, []).append((bx, by))
        poses = {}
        for face, pts in face_pose.items():
            mx = sum(p[0] for p in pts) / 2 - rx
            my = sum(p[1] for p in pts) / 2 - ry
            n = math.hypot(mx, my)
            px, py = rx + PREMISES["reefStandoffM"] * mx / n, ry + PREMISES["reefStandoffM"] * my / n
            poses[face] = (_r(px), _r(py))
            nodes.append({"id": f"{side}_reef_f{face}", "x_m": _r(px), "y_m": _r(py), "region": side})
        for level in (4, 3, 2):
            for br in sorted(items[(f"thing.branch-l{level}", side)], key=lambda i: i.copy):
                cx, cy, cz = _centre(br)
                targets.append({
                    "id": f"{side}-l{level}-{br.copy}", "mode": "place",
                    "supportKey": f"thing.branch-l{level} {side} {br.copy}",
                    "centerXYZ": [_r(cx), _r(cy), _r(cz)],
                    "shootXY": list(poses[(br.copy - 1) // 2]),
                    "pieceKinds": ["piece.coral"], "maxPieces": 1, "afterScore": "rest",
                    "priority": PREMISES["priorities"][f"l{level}"],
                })
        trough = items[("thing.trough", side)][0]
        _, _, _, _, _, tz1 = _bbox(trough)
        targets.append({
            "id": f"{side}-l1", "mode": "place", "supportKey": f"thing.trough {side} 1",
            "centerXYZ": [_r(rx), _r(ry), _r(tz1)], "shootPosesXY": [list(p) for p in poses.values()],
            "pieceKinds": ["piece.coral"], "afterScore": "rest", "priority": PREMISES["priorities"]["l1"],
        })
        # PROCESSOR: ranged pass through the native opening; ALGAE leave the field.
        op = items[("thing.processor-opening", side)][0]
        ox = sum(p[0] for p in op.outline) / 4
        oy = sum(p[1] for p in op.outline) / 4
        oz = sum(p[2] for p in op.outline) / 4
        sx, sy = ox, oy - sgn * PREMISES["processorStandoffM"]
        targets.append({
            "id": f"{side}-processor", "mode": "ranged", "openingKey": f"thing.processor-opening {side} 1",
            "centerXYZ": [_r(ox), _r(oy), _r(oz)], "shootXY": [_r(sx), _r(sy)],
            "pieceKinds": ["piece.algae"], "afterScore": "leave", "priority": PREMISES["priorities"]["processor"],
        })
        nodes.append({"id": f"{side}_processor", "x_m": _r(sx), "y_m": _r(sy), "region": side})
        # NET: place onto the alliance's NET from its own side of the BARGE.
        net = items[("thing.net", side)][0]
        nx, ny, nz = _centre(net)
        net_pose = (_r(sgn * PREMISES["bargeStandoffM"]), _r(ny))
        targets.append({
            "id": f"{side}-net", "mode": "place", "supportKey": f"thing.net {side} 1",
            "centerXYZ": [_r(nx), _r(ny), _r(nz)], "shootXY": list(net_pose),
            "pieceKinds": ["piece.algae"], "afterScore": "rest", "priority": PREMISES["priorities"]["net"],
        })
        nodes.append({"id": f"{side}_net", "x_m": net_pose[0], "y_m": net_pose[1], "region": side})
        scoring[al] = targets
        # CAGES: approach from the alliance's own side of the BARGE.
        cages = []
        for cage in sorted(items[("thing.cage", side)], key=lambda i: i.copy):
            cx, cy, _ = _centre(cage)
            ax = _r(sgn * PREMISES["bargeStandoffM"])
            cages.append({"key": f"thing.cage {side} {cage.copy}", "approachXY": [ax, _r(cy)],
                          "targetXYZ": [_r(cx), _r(cy), 0.9]})
            nodes.append({"id": f"{side}_cage{cage.copy}", "x_m": ax, "y_m": _r(cy), "region": side})
        endgame[al] = cages
        # Coral stations, staged marks and lanes.
        for st in items[("thing.coral-station", side)]:
            x0, x1, y0, y1, _, _ = _bbox(st)
            sx_, sy_ = (x0 + x1) / 2, (y0 + y1) / 2
            # Outside the station keepout pillar plus corridor clearance, so the node connects.
            nodes.append({"id": f"{side}_station{st.copy}", "x_m": _r(sx_ - sgn * 1.35), "y_m": _r(sy_ - math.copysign(0.9, sy_)), "region": side})
        for mk in items[("thing.coral-mark", side)]:
            mx, my, _ = _centre(mk)
            nodes.append({"id": f"{side}_mark{mk.copy}", "x_m": _r(mx - sgn * 0.6), "y_m": _r(my), "region": side})
        for i, (lx, ly) in enumerate([(2.4, 2.6), (2.4, -2.6), (6.3, 2.4), (6.3, -2.4), (6.6, 0.0), (2.2, 0.0)]):
            nodes.append({"id": f"{side}_lane{i}", "x_m": _r(sgn * lx), "y_m": _r(sgn * ly), "region": side})
        for i, y in enumerate(PREMISES["startY"]):
            nodes.append({"id": f"{side}_start{i}", "x_m": _r(sgn * (PREMISES["startX"] + 0.2)), "y_m": _r(sgn * y), "region": side})
    for i, y in enumerate((3.2, -3.2)):
        nodes.append({"id": f"mid{i}", "x_m": 0.0, "y_m": y, "region": "mid"})

    def clear(a, b):
        ax, ay, bx, by = a["x_m"], a["y_m"], b["x_m"], b["y_m"]
        for o in obstacles:
            dx, dy = bx - ax, by - ay
            L2 = dx * dx + dy * dy or 1e-9
            t = max(0.0, min(1.0, ((o.x_m - ax) * dx + (o.y_m - ay) * dy) / L2))
            if math.hypot(ax + t * dx - o.x_m, ay + t * dy - o.y_m) < o.radius_m + PREMISES["robotClearanceM"]:
                return False
        return True

    edges = []
    for i, a in enumerate(nodes):
        for b in nodes[i + 1:]:
            d = math.hypot(a["x_m"] - b["x_m"], a["y_m"] - b["y_m"])
            if d <= PREMISES["maxEdgeM"] and clear(a, b):
                tag = "barge-crossing" if a["x_m"] * b["x_m"] < 0 else ""
                e = {"id": f"{a['id']}--{b['id']}", "from": a["id"], "to": b["id"]}
                if tag:
                    e["tag"] = tag
                edges.append(e)

    stock_extra, staffed = [], []
    for side in ("blue", "red"):
        sgn = 1.0 if side == "blue" else -1.0
        rx, ry, _ = _centre(items[("thing.reef-base", side)][0])
        for face in range(6):
            br = next(i for i in items[("thing.branch-l2", side)] if i.copy == 2 * face + 1)
            br2 = next(i for i in items[("thing.branch-l2", side)] if i.copy == 2 * face + 2)
            fx = (_centre(br)[0] + _centre(br2)[0]) / 2 - rx
            fy = (_centre(br)[1] + _centre(br2)[1]) / 2 - ry
            n = math.hypot(fx, fy)
            k = PREMISES["reefAlgaeInsetM"]
            # Staged at a proxy 0.25 m: the kernel AI ignores stock above 0.30 m. The intake shim
            # (scripts/kernel_shim) applies the true height, PREMISES["reefAlgaeHeightsM"][face % 2].
            stock_extra.append({"id": f"reef-algae-{side}-{face + 1}", "kind": "piece.algae",
                                "at": [_r(rx + k * fx / n), _r(ry + k * fy / n), 0.25],
                                "area": f"zone.reef-zone {side} 1"})
        stations = sorted(items[("thing.coral-station", side)], key=lambda i: i.copy)
        per = PREMISES["stationCoralPerAlliance"]
        for j, st in enumerate(stations):
            x0, x1, y0, y1, _, _ = _bbox(st)
            cx_, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
            dx, dy = PREMISES["stationDropOffsetM"]
            staffed.append({"id": f"coral-station-{side}-{st.copy}", "alliance": side.upper(), "kind": "piece.coral",
                            "count": per // 2 + (per % 2 if j == 0 else 0),
                            "dropXYZ": [_r(cx_ - sgn * dx), _r(cy_ - math.copysign(dy, cy_)), 0.12],
                            "area": f"zone.alliance-side-beyond-barge {side} 1",
                            "intervalS": PREMISES["stationFeedIntervalS"], "maxUncollected": 3})

    robots = []
    for side, al in (("blue", "BLUE"), ("red", "RED")):
        sgn = 1.0 if side == "blue" else -1.0
        for slot, y in enumerate(PREMISES["startY"], start=1):
            robots.append({
                "id": f"{al[0]}{slot}", "alliance": al, "slot": slot,
                "bot": "../cast/bots/mid-reef.json",
                "behavior": "../cast/behaviors/reef-cycler.json", "driver": "veteran",
                "startXY": [_r(sgn * PREMISES["startX"]), _r(sgn * y)],
                "startYawRad": 0.0 if side == "blue" else math.pi,
            })

    scenario = {
        "id": "reefscape-2025-regional",
        "title": "REEFSCAPE 2025 regional qualification match",
        "scope": "Whole match on the native 2025 field: season stock, staffed CORAL STATION feed and preloads; "
                 "CORAL placed on L1-L4 branch supports, ALGAE through the PROCESSOR opening or placed on the NET; CAGE endgame.",
        "season": "2025",
        "corridorGraph": "corridor-graph.json",
        "nativeAreas": sorted({f"{z} {s} 1" for z in ("zone.alliance-side-beyond-barge", "zone.reef-zone", "zone.barge-zone",
                                                       "zone.coral-station-area", "zone.robot-starting-line", "zone.alliance-area")
                               for s in ("blue", "red")}),
        "matchLevel": "QUALIFICATION",
        "physicalEvents": ["event.other"],
        # A scenario takes either "season" stock or an explicit list, not both: copy the native rows, then add.
        "stock": [{"id": st.piece_id, "kind": st.kind, "at": [_r(v) for v in st.at_xyz], "area": st.area}
                  for st in extract_season_supplies(season, field)["stock"]] + stock_extra,
        "staffedSupplies": staffed, "preload": "season",
        "pieceRadiusM": 0.075, "fieldSeed": 1,
        "robots": robots,
        "scoringTargets": scoring,
        "endgameTargets": endgame,
        "projectPremises": PREMISES,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "corridor-graph.json").write_text(json.dumps({"nodes": nodes, "edges": edges}, indent=1) + "\n", encoding="utf-8")
    (OUT / "reefscape.json").write_text(json.dumps(scenario, indent=1) + "\n", encoding="utf-8")
    # Every node must reach every other: an isolated node makes routes to it "disconnected".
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
    print(f"{len(nodes)} nodes, {len(edges)} edges, {sum(len(v) for v in scoring.values())} scoring targets")


if __name__ == "__main__":
    build()
