"""Build the 2025 REEFSCAPE scenarios and repaired cast from the seeded starter.

Uses the installed 2025 season geometry and seeded-cast baseline to emit:
- kickoff/cast/{bots,alliances,partners}/ (repaired L4 CORAL and NET ALGAE reach)
- kickoff/scenario/reefscape.json (full 6-robot regional qualification field)
- kickoff/scenario/solo-scenario.json (1-robot B1 solo capability field)
- kickoff/scenario/scenario-reef-coral-rp.json (4-level Reef + Coopertition CORAL RP)
- kickoff/scenario/scenario-algae-processor.json (ALGAE NET vs PROCESSOR + human return)
- kickoff/scenario/scenario-barge-solo.json (solo Shallow 1.375 m vs Deep 0.689 m CAGE climb)
- kickoff/scenario/scenario-barge-alliance.json (alliance BARGE RP >= 16 pts)
- kickoff/scenario/scenario-coral-station.json (CORAL STATION chute-feed isolation)

Run with Python >= 3.14 (and the 2025 season pack installed):
    python scripts/build_scenario.py
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from frc_design_kernel.trials.ai_targets import _aim_yaw_for_port
from frc_design_kernel.trials.concept_collision import obb_overlaps_obstacles, prepare_polygon_obstacles
from frc_design_kernel.trials.concept_geometry import extract_polygon_obstacles, extract_season_supplies
from frc_design_kernel.trials.concept_spec import OutputPortSpec
from game_model.geometry import season_geometry
from game_model.installed import load_installed

ROOT = Path(__file__).resolve().parents[1]
SEEDED = ROOT / "kickoff" / "seeded-cast"
OUT = ROOT / "kickoff" / "scenario"
CAST = ROOT / "kickoff" / "cast"
SEASON = "2025"

PREMISES = {
    # Priorities aligned with native TELEOP match points: L4=5, L3=4, L2=3, L1=2, NET=4.5, PROCESSOR=3.5
    # (NET outranks PROCESSOR in general play because PROCESSOR returns an ALGAE to the opponent).
    "priorities": {
        "thing.branch-l4": 5.0,
        "thing.branch-l3": 4.0,
        "thing.branch-l2": 3.0,
        "thing.trough": 2.0,
        "thing.net": 4.5,
        "thing.processor-opening": 3.5,
    },
    "pieces": {
        "thing.branch-l4": "piece.coral",
        "thing.branch-l3": "piece.coral",
        "thing.branch-l2": "piece.coral",
        "thing.trough": "piece.coral",
        "thing.net": "piece.algae",
        "thing.processor-opening": "piece.algae",
    },
}

REPAIRS = {
    "median-cycler.json": {"coral": (1.90, 1.95)},
    "strong-cycler.json": {"coral": (1.90, 2.35), "algae": (2.30, 2.35)},
}


def _r(v: float) -> float:
    return round(float(v), 4)


def _write(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


def build_cast() -> None:
    for bot in sorted((SEEDED / "bots").glob("*.json")):
        data = json.loads(bot.read_text(encoding="utf-8"))
        for piece, (release, height) in REPAIRS.get(bot.name, {}).items():
            out = next(o for o in data["outputs"] if piece in o["pieces"])
            out["place"]["releaseHeight"].update(
                max=release,
                basis=f"Project repair: reach the seeded {piece.upper()} targets",
            )
            data["body"]["maxHeight"].update(
                value=max(height, data["body"]["maxHeight"]["value"]),
                basis="Project repair: carriage reaches the release height",
            )
        if bot.name == "strong-cycler.json":
            data["drive"]["topSpeed"].update(value=4.6, basis="Heavy tall-elevator dual-mechanism cruise speed")
            data["drive"]["accel"].update(value=4.6, basis="Conservative acceleration for tall 2.35 m dual-mechanism robot")
        _write(CAST / "bots" / bot.name, data)

    for folder, key in (("alliances", "members"), ("partners", "slots")):
        for src in sorted((SEEDED / folder).glob("*.json")):
            data = json.loads(src.read_text(encoding="utf-8"))
            members = data[key].values() if isinstance(data[key], dict) else data[key]
            for m in members:
                if "bot" in m:
                    m["bot"] = f"../bots/{Path(m['bot']).name}"
                if "behavior" in m:
                    m["behavior"] = f"../../behaviors/{Path(m['behavior']).name}"
            _write(CAST / folder / src.name, data)

    _write(
        CAST / "ecosystems" / "strong-red.json",
        {
            "schema": "agent-frc/concept-ecosystem@1",
            "id": "strong-red",
            "name": "Strong RED opponents",
            "basis": "RED is three repaired championship cyclers (L4 + NET) with elite drivers; BLUE partners unchanged.",
            "slots": {
                "R1": {"bot": "../bots/strong-cycler.json", "behavior": "../../behaviors/independent-cycler.json", "driver": "elite"},
                "R2": {"bot": "../bots/strong-cycler.json", "behavior": "../../behaviors/independent-cycler.json", "driver": "elite"},
                "R3": {"bot": "../bots/strong-cycler.json", "behavior": "../../behaviors/independent-cycler.json", "driver": "elite"},
            },
        },
    )


def _trough_poses(side: str, prep_obs) -> list[list[float]]:
    cx = 4.285 if side == "blue" else -4.285
    out = OutputPortSpec("out", "front", "place", 0.45)
    poses = []
    for deg in (0, 60, 120, 180, 240, 300):
        rad = math.radians(deg)
        for dist in (1.52, 1.62, 1.72):
            px, py = _r(cx + dist * math.cos(rad)), _r(dist * math.sin(rad))
            yaw = _aim_yaw_for_port((px, py), (cx, 0.0, 0.457), out)
            if not obb_overlaps_obstacles((px, py), yaw, 0.43, 0.43, 0.05, 0.62, prep_obs):
                poses.append([px, py])
                break
    return poses


def _net_poses(side: str, prep_obs) -> list[list[float]]:
    x = 0.80 if side == "blue" else -0.80
    ys = (-2.065, -1.25, -2.90) if side == "blue" else (2.065, 1.25, 2.90)
    cy = -2.065 if side == "blue" else 2.065
    out = OutputPortSpec("net-out", "front", "place", 0.6)
    poses = []
    for y in ys:
        yaw = _aim_yaw_for_port((x, y), (0.0, cy, 2.20), out)
        if not obb_overlaps_obstacles((x, y), yaw, 0.43, 0.43, 0.05, 0.62, prep_obs):
            poses.append([_r(x), _r(y)])
    return poses


def _endgame_targets() -> dict[str, list[dict]]:
    # Native 2025 CAGE positions: copy 1 & 3 are Deep (z=[0.079, 0.689] m); copy 2 is Shallow (z=[0.765, 1.375] m).
    return {
        "BLUE": [
            {
                "key": "thing.cage blue 1",
                "approachXY": [0.65, -1.052],
                "targetXYZ": [0.0, -1.052, 0.689],
                "endsXYZ": [[0.0, -1.402, 0.689], [0.0, -0.702, 0.689]],
                "awardIds": ["award.deep-cage"],
                "periods": ["TELEOP"],
                "pointsByPeriod": {"TELEOP": 12.0},
                "minReachHeightM": 0.50,
                "levelRank": 1,
            },
            {
                "key": "thing.cage blue 3",
                "approachXY": [0.65, -3.241],
                "targetXYZ": [-0.007, -3.241, 0.689],
                "endsXYZ": [[-0.007, -3.591, 0.689], [-0.007, -2.891, 0.689]],
                "awardIds": ["award.deep-cage"],
                "periods": ["TELEOP"],
                "pointsByPeriod": {"TELEOP": 12.0},
                "minReachHeightM": 0.50,
                "levelRank": 1,
            },
            {
                "key": "thing.cage blue 2",
                "approachXY": [0.65, -2.143],
                "targetXYZ": [0.0, -2.143, 1.375],
                "endsXYZ": [[0.0, -2.493, 1.375], [0.0, -1.793, 1.375]],
                "awardIds": ["award.shallow-cage"],
                "periods": ["TELEOP"],
                "pointsByPeriod": {"TELEOP": 6.0},
                "minReachHeightM": 0.90,
                "levelRank": 1,
            },
        ],
        "RED": [
            {
                "key": "thing.cage red 1",
                "approachXY": [-0.65, 1.053],
                "targetXYZ": [0.0, 1.053, 0.689],
                "endsXYZ": [[0.0, 0.703, 0.689], [0.0, 1.403, 0.689]],
                "awardIds": ["award.deep-cage"],
                "periods": ["TELEOP"],
                "pointsByPeriod": {"TELEOP": 12.0},
                "minReachHeightM": 0.50,
                "levelRank": 1,
            },
            {
                "key": "thing.cage red 3",
                "approachXY": [-0.65, 3.227],
                "targetXYZ": [-0.007, 3.227, 0.689],
                "endsXYZ": [[-0.007, 2.877, 0.689], [-0.007, 3.577, 0.689]],
                "awardIds": ["award.deep-cage"],
                "periods": ["TELEOP"],
                "pointsByPeriod": {"TELEOP": 12.0},
                "minReachHeightM": 0.50,
                "levelRank": 1,
            },
            {
                "key": "thing.cage red 2",
                "approachXY": [-0.65, 2.136],
                "targetXYZ": [-0.007, 2.136, 1.375],
                "endsXYZ": [[-0.007, 1.786, 1.375], [-0.007, 2.486, 1.375]],
                "awardIds": ["award.shallow-cage"],
                "periods": ["TELEOP"],
                "pointsByPeriod": {"TELEOP": 6.0},
                "minReachHeightM": 0.90,
                "levelRank": 1,
            },
        ],
    }


def _staffed_supplies(season, field) -> list[dict]:
    sup = extract_season_supplies(season, field)
    out = []
    for s in sup["staffed_supplies"]:
        dx, dy = float(s.chute_dir_xyz[0]), float(s.chute_dir_xyz[1])
        hn = math.hypot(dx, dy) or 1.0
        ux, uy = dx / hn, dy / hn
        # Place rackXYZ directly behind chuteTopXYZ along -chuteDirXYZ so human carries always face inward.
        rack = [_r(s.chute_top_xyz[0] - ux * 1.45), _r(s.chute_top_xyz[1] - uy * 1.45), 0.06]
        out.append({
            "id": s.supply_id,
            "alliance": s.alliance,
            "kind": s.kind,
            "count": s.count,
            "dropXYZ": [_r(c) for c in s.drop_xyz],
            "area": s.area,
            "intervalS": s.interval_s,
            "maxUncollected": s.max_uncollected,
            "rackXYZ": rack,
            "chuteTopXYZ": [_r(c) for c in s.chute_top_xyz],
            "chuteDirXYZ": [_r(c) for c in s.chute_dir_xyz],
            "blockedInAuto": s.blocked_in_auto,
            "stationHumans": s.station_humans,
            "routeKind": s.route_kind,
        })
    return out


def _scoring_targets(seeded: dict, prep_obs, *, processor_priority: float = 3.5, net_priority: float = 4.5) -> dict:
    targets = {}
    for al, raw in seeded["scoringTargets"].items():
        side = al.lower()
        kept = []
        for t in raw if isinstance(raw, list) else [raw]:
            key = t.get("supportKey") or t.get("openingKey") or ""
            row = key.split()[0]
            if row not in PREMISES["priorities"]:
                continue
            item = dict(t)
            prio = PREMISES["priorities"][row]
            if row == "thing.processor-opening":
                prio = processor_priority
            elif row == "thing.net":
                prio = net_priority
            item["priority"] = prio
            item["pieceKinds"] = [PREMISES["pieces"][row]]
            if row.startswith("thing.branch"):
                item["maxPieces"] = 1
            elif row == "thing.trough":
                poses = _trough_poses(side, prep_obs)
                item["shootXY"] = poses[0]
                item["shootPosesXY"] = poses
            elif row == "thing.net":
                poses = _net_poses(side, prep_obs)
                item["shootXY"] = poses[0]
                item["shootPosesXY"] = poses
            kept.append(item)
        targets[al] = kept
    return targets


def main() -> None:
    build_cast()
    season = load_installed(SEASON)
    field = season_geometry(season)
    polys = extract_polygon_obstacles(field)
    prep_obs = prepare_polygon_obstacles(polys)
    seeded = json.loads((SEEDED / "scenario.json").read_text(encoding="utf-8"))

    staffed = _staffed_supplies(season, field)
    endgame = _endgame_targets()
    targets = _scoring_targets(seeded, prep_obs)
    robots = [
        dict(r, bot=f"../cast/bots/{Path(r['bot']).name}", behavior="../behaviors/cast-cycler.json")
        for r in seeded["robots"]
    ]

    base = {
        "id": "reefscape-2025-regional",
        "title": "REEFSCAPE 2025 full native field, six median cyclers",
        "scope": (
            "Full native 2025 field and rules: 12 CORAL/ALGAE marks, 12 REEF ALGAE, 2 CORAL STATIONS per alliance "
            "(aligned chute racks), preloads, paying REEF L1-L4 (branch maxPieces=1), NET, PROCESSOR, and CAGEs."
        ),
        "season": SEASON,
        "corridorGraph": "corridor-graph.json",
        "nativeAreas": seeded["nativeAreas"],
        "matchLevel": "QUALIFICATION",
        "physicalEvents": seeded.get("physicalEvents", ["event.regional-district"]),
        "clearanceMarginM": 0.02,
        "useFieldObstacles": True,
        "robots": robots,
        "stock": "season",
        "staffedSupplies": staffed,
        "preload": "season",
        "scoringTargets": targets,
        "endgameTargets": endgame,
        "projectPremises": PREMISES,
    }

    solo = {
        **base,
        "id": "reefscape-2025-solo",
        "title": "REEFSCAPE 2025 solo capability field (B1 only)",
        "scope": "Solo B1 capability evaluation on the full native 2025 field and rules (no partners or opponents).",
        "robots": [robots[0]],
    }

    # Opportunity 1: Reef levels & CORAL RP (L1-L4 coverage + optional Coopertition PROCESSOR credit)
    reef_coral_rp_robots = [
        robots[0],
        {**robots[1], "bot": "../cast/bots/kit-workhorse.json", "behavior": "../behaviors/reef-l1-sprinter.json", "driver": "veteran"},
        {**robots[2], "bot": "../cast/bots/strong-cycler.json", "behavior": "../behaviors/reef-processor-coop.json", "driver": "elite"},
        robots[3],
        {**robots[4], "bot": "../cast/bots/strong-cycler.json", "behavior": "../behaviors/reef-processor-coop.json", "driver": "elite"},
        {**robots[5], "bot": "../cast/bots/kit-workhorse.json", "behavior": "../behaviors/corridor-warden.json", "driver": "veteran"},
    ]
    reef_coral_rp = {
        **base,
        "id": "reefscape-2025-reef-coral-rp",
        "title": "REEFSCAPE 2025 Reef levels L1-L4 & CORAL/Coopertition RP field",
        "scope": (
            "Full 6-robot match where partners fill L1/L2/L3 and processor Coopertition (2+ ALGAE each) "
            "while B1 drives Reef L4/L1-L4 throughput toward CORAL RP."
        ),
        "robots": reef_coral_rp_robots,
    }

    # Opportunity 2: Algae NET vs PROCESSOR (+ human CORAL station return via afterScore)
    algae_targets_proc = _scoring_targets(seeded, prep_obs, processor_priority=4.6, net_priority=2.5)
    algae_proc = {
        **solo,
        "id": "reefscape-2025-algae-processor",
        "title": "REEFSCAPE 2025 ALGAE NET vs PROCESSOR isolation (B1 solo)",
        "scope": (
            "Solo evaluation of ALGAE extraction and PROCESSOR vs NET scoring, including native "
            "afterScore CORAL STATION replenishment."
        ),
        "scoringTargets": algae_targets_proc,
        "robots": [{**robots[0], "driver": "elite"}],
    }

    # Opportunity 3: Barge climb levels (Shallow 1.375 m vs Deep 0.689 m vs Park) & BARGE RP (>= 16 pts)
    barge_solo = {
        **solo,
        "id": "reefscape-2025-barge-solo",
        "title": "REEFSCAPE 2025 solo BARGE CAGE climb isolation (Shallow 1.375 m vs Deep 0.689 m)",
        "scope": "Solo B1 endgame evaluation comparing Deep Cage (0.689 m, 12 pts), Shallow Cage (1.375 m), and Park/no-climb.",
        "robots": [{**robots[0], "driver": "elite"}],
    }
    barge_alliance_robots = [
        {**robots[0], "driver": "elite"},
        {**robots[1], "bot": "../concepts/l4-express.json", "behavior": "../behaviors/cast-cycler.json", "driver": "elite"},
        {**robots[2], "bot": "../cast/bots/kit-workhorse.json", "behavior": "../behaviors/corridor-warden.json", "driver": "veteran"},
        {**robots[3], "driver": "elite"},
        {**robots[4], "driver": "elite"},
        {**robots[5], "bot": "../cast/bots/kit-workhorse.json", "behavior": "../behaviors/corridor-warden.json", "driver": "veteran"},
    ]
    barge_alliance = {
        **base,
        "id": "reefscape-2025-barge-alliance",
        "title": "REEFSCAPE 2025 alliance BARGE RP (>= 16 pts) field",
        "scope": "Alliance endgame match where B1 + B2 climb toward BARGE RP (>= 16 pts) while B3/R3 anchor mid-field corridors.",
        "robots": barge_alliance_robots,
    }

    # Opportunity 4: CORAL STATION chute-feed isolation (no floor coral marks, human chute drops only)
    season_stock = extract_season_supplies(season, field)["stock"]
    reef_algae_only = [
        {"id": s.piece_id, "kind": s.kind, "at": [_r(c) for c in s.at_xyz], "area": s.area}
        for s in season_stock
        if s.kind == "piece.algae" and s.area == "zone.reef-zone blue 1"
    ]
    coral_station_b1 = {
        **robots[0],
        "driver": "elite",
    }
    coral_station = {
        **solo,
        "id": "reefscape-2025-coral-station",
        "title": "REEFSCAPE 2025 CORAL STATION human-chute route isolation (B1 solo)",
        "scope": "Isolates CORAL STATION human chute feeding (route.coral-through-coral-station-human-player) with aligned human players.",
        "robots": [coral_station_b1],
        "stock": reef_algae_only,
    }

    OUT.mkdir(parents=True, exist_ok=True)
    for fname, doc in (
        ("reefscape.json", base),
        ("solo-scenario.json", solo),
        ("scenario-reef-coral-rp.json", reef_coral_rp),
        ("scenario-algae-processor.json", algae_proc),
        ("scenario-barge-solo.json", barge_solo),
        ("scenario-barge-alliance.json", barge_alliance),
        ("scenario-coral-station.json", coral_station),
    ):
        (OUT / fname).write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote 7 scenarios in {OUT}; BLUE targets={len(targets['BLUE'])}, staffed={len(staffed)}")


if __name__ == "__main__":
    main()
