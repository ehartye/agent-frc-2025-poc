"""Write the 2025 REEFSCAPE candidate concept bots (frc-design-kernel/concept@1) and behaviors.

Base candidate pool (all starting from the project's repaired median-cycler calibration):
- l4-express: CORAL-only fast two-stage elevator to L4 (1.83 m) + DEEP CAGE climb
- reef-and-net: CORAL on L1-L4 + REEF ALGAE into NET/PROCESSOR + DEEP CAGE climb
- low-reef-sprinter: short, light, fast L1-L3 CORAL cycler + DEEP CAGE climb

Opportunity variants (for per-opportunity 3D studies only):
- reef-and-net-shallow: REEF/NET variant with 1.45 m telescoping reach for Shallow CAGE (1.375 m)

Run with Python >= 3.14:
    python scripts/build_concepts.py
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "kickoff" / "cast" / "bots" / "median-cycler.json").read_text(encoding="utf-8"))
SEEDED_BEH = ROOT / "kickoff" / "seeded-cast" / "behaviors"
OUT = ROOT / "kickoff" / "concepts"
BEH_OUT = ROOT / "kickoff" / "behaviors"


def q(value, unit, basis):
    return {"value": value, "unit": unit, "label": "assumed", "basis": basis}


def band(lo, hi, unit, basis):
    return {"min": lo, "max": hi, "unit": unit, "label": "assumed", "basis": basis}


def concept(cid, name, basis):
    c = copy.deepcopy(BASE)
    c.update({"id": cid, "name": name, "basis": basis})
    return c


def l4_express():
    c = concept(
        "l4-express",
        "L4 Express",
        "CORAL-only cycler with a fast two-stage elevator that reaches L4, and a DEEP CAGE climb.",
    )
    c["body"]["maxHeight"] = q(2.05, "m", "Two-stage elevator carriage clears the L4 BRANCH (1.83 m) with margin")
    out = c["outputs"][0]
    out["place"]["releaseHeight"] = band(0.40, 1.95, "m", "Coral end effector from L1 TROUGH to above L4")
    out["place"]["liftRate"] = q(2.2, "m/s", "Two-stage continuous elevator, about 0.8 s floor to L4")
    out["secondsPerPiece"] = q(0.40, "s", "Seeded placement cadence with a dedicated coral roller")
    c["drive"]["topSpeed"] = q(4.4, "m/s", "Seeded median swerve; the tall elevator limits harder acceleration")
    c["endgame"] = {
        "climbTime": q(4.0, "s", "DEEP CAGE winch climb after a latch"),
        "reachHeight": q(0.75, "m", "Reaches 0.689 m DEEP CAGE with margin"),
    }
    c["mass"].update({"min": 46.0, "max": 51.0, "basis": "Elevator, climber and swerve: 88-98% of the 52.16 kg limit"})
    return c


def reef_and_net():
    c = concept(
        "reef-and-net",
        "Reef and Net",
        "CORAL on every level plus REEF ALGAE pulled and placed in the NET or PROCESSOR, and a DEEP CAGE climb.",
    )
    c["body"]["maxHeight"] = q(2.35, "m", "Elevator carriage reaches over the NET (2.20 m)")
    c["inputs"].append({
        "id": "algae-in",
        "face": "front",
        "pieces": ["algae"],
        "width": q(0.45, "m", "Algae arm aperture between the coral rollers"),
        "extension": q(0.20, "m", "Algae arm deploys past the bumper to the REEF"),
        "headingTolerance": q(30.0, "deg", "Square up to the REEF face"),
        "secondsPerPiece": q(0.6, "s", "Pull an ALGAE off the REEF"),
        "requiresStop": True,
        "acquireHeight": band(0.0, 1.45, "m", "Floor ALGAE and both REEF ALGAE heights (1.05 m and 1.35 m)"),
    })
    c["storage"]["capacity"]["algae"] = q(1.0, "pieces", "One ALGAE in the arm alongside one CORAL")
    c["storage"]["transferTime"] = q(0.65, "s", "Internal CORAL/ALGAE handoff latency on shared two-mechanism carriage")
    out = c["outputs"][0]
    out["secondsPerPiece"] = q(0.35, "s", "Fast coral spit-roller placement")
    out["place"]["releaseHeight"] = band(0.40, 1.95, "m", "Coral end effector from L1 TROUGH to above L4")
    out["place"]["liftRate"] = q(3.0, "m/s", "Two-stage continuous elevator (~0.40 s to L4)")
    c["outputs"].append({
        "id": "net-out",
        "face": "front",
        "kind": "place",
        "pieces": ["algae"],
        "secondsPerPiece": q(0.6, "s", "Algae arm flick into the NET or PROCESSOR"),
        "requiresStop": True,
        "successFraction": q(0.92, "1", "NET/PROCESSOR placement reliability"),
        "place": {
            "standOff": band(0.05, 0.35, "m", "Robot against the BARGE or PROCESSOR"),
            "headingTolerance": q(15.0, "deg", "Square to the BARGE or PROCESSOR"),
            "releaseHeight": band(0.30, 2.30, "m", "Arm spans PROCESSOR (0.43 m) through NET (2.20 m)"),
            "liftRate": q(2.4, "m/s", "Shared elevator"),
        },
    })
    c["drive"]["topSpeed"] = q(4.0, "m/s", "Heavier robot (47-51.5 kg) with two mechanisms on the elevator")
    c["drive"]["accel"] = q(4.2, "m/s2", "Conservative acceleration for high-CG two-mechanism robot")
    c["drive"]["rotation"] = q(240.0, "deg/s", "Conservative yaw rate for tall two-mechanism robot")
    c["endgame"] = {
        "climbTime": q(4.5, "s", "DEEP CAGE winch climb; extra mass slows it"),
        "reachHeight": q(0.75, "m", "Reaches 0.689 m DEEP CAGE with margin"),
    }
    c["mass"].update({"min": 47.0, "max": 51.5, "basis": "Two mechanisms, climber and swerve: 90-99% of the 52.16 kg limit"})
    return c


def reef_and_net_shallow():
    c = reef_and_net()
    c.update({
        "id": "reef-and-net-shallow",
        "name": "Reef and Net (Shallow Cage Reach)",
        "basis": "Reef-and-Net variant with 1.38 m hook reach targeting the 1.375 m SHALLOW CAGE under the 1.602 m NET.",
    })
    c["endgame"] = {
        "climbTime": q(4.5, "s", "SHALLOW CAGE climb using extended elevator/hook"),
        "reachHeight": q(1.38, "m", "Reaches 1.375 m SHALLOW CAGE (thing.cage blue 2) while clearing the 1.602 m NET overhead"),
        "targetKey": "thing.cage blue 2",
        "periods": ["TELEOP"],
    }
    return c


def low_reef_sprinter():
    c = concept(
        "low-reef-sprinter",
        "Low Reef Sprinter",
        "Short, light CORAL cycler that places on L1-L3 only, drives fastest and takes a DEEP CAGE.",
    )
    c["body"]["maxHeight"] = q(1.40, "m", "Single-stage lift clears L3 (1.21 m) but not L4 (1.83 m)")
    out = c["outputs"][0]
    out["place"]["releaseHeight"] = band(0.40, 1.30, "m", "Coral end effector from L1 TROUGH to L3")
    out["place"]["liftRate"] = q(1.6, "m/s", "Single-stage lift, short travel")
    out["secondsPerPiece"] = q(0.35, "s", "Low, stable placement")
    c["drive"]["topSpeed"] = q(5.0, "m/s", "Low centre of mass allows a faster gearing")
    c["drive"]["accel"] = q(5.5, "m/s2", "Low centre of mass resists tipping")
    c["endgame"] = {
        "climbTime": q(4.0, "s", "DEEP CAGE winch climb after a latch"),
        "reachHeight": q(0.75, "m", "Reaches 0.689 m DEEP CAGE with margin"),
    }
    c["mass"].update({"min": 40.0, "max": 46.0, "basis": "No tall elevator: 77-88% of the 52.16 kg limit"})
    return c


def _write(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


def build_behaviors() -> None:
    base_cyc = json.loads((SEEDED_BEH / "independent-cycler.json").read_text(encoding="utf-8"))
    # Clean 2025 independent-cycler (no closed-window ferry/defend deadweight, 12-pt DEEP CAGE budget)
    ind = copy.deepcopy(base_cyc)
    ind["label"] = "Independent Cycler + DEEP CAGE climb"
    ind.pop("custom", None)
    ind["behaviors"] = [
        {"module": "endgame_climb", "priority": 4.0, "params": {"start_remaining_s": 16.0, "expected_points": 12.0, "cycle_points": 4.0}},
        {"module": "score_target", "priority": 3.0, "params": {"min_batch": 1, "when_closed": "stage"}},
        {"module": "collect_stock", "priority": 2.0, "params": {"fill_target": 1}},
        {"module": "defend_zone", "priority": 0.6, "when": {"phases": ["DRIVER_OPERATED"], "max_remaining_s": 45.0}, "params": {"pin_margin_frac": 0.78}},
    ]
    _write(BEH_OUT / "independent-cycler.json", ind)

    cast_cyc = copy.deepcopy(ind)
    cast_cyc["label"] = "Cast Cycler + DEEP CAGE + Defense Fallback"
    cast_cyc["behaviors"][-1] = {"module": "defend_zone", "priority": 0.6, "when": {"phases": ["DRIVER_OPERATED"]}, "params": {"pin_margin_frac": 0.78}}
    _write(BEH_OUT / "cast-cycler.json", cast_cyc)

    shallow = copy.deepcopy(ind)
    shallow["label"] = "Cycler + SHALLOW CAGE climb"
    shallow["arbiter"]["cooldown_s"] = 0.5
    shallow["behaviors"][0]["params"] = {"start_remaining_s": 18.0, "expected_points": 6.0, "cycle_points": 2.0}
    _write(BEH_OUT / "shallow-climb-cycler.json", shallow)

    no_climb = copy.deepcopy(ind)
    no_climb["label"] = "Pure Cycler (no climb)"
    no_climb["behaviors"] = [m for m in ind["behaviors"] if m["module"] != "endgame_climb"]
    _write(BEH_OUT / "no-climb-cycler.json", no_climb)

    algae_no_climb = copy.deepcopy(no_climb)
    algae_no_climb["label"] = "ALGAE REEF + NET/PROCESSOR cycler (no climb)"
    for k, v in algae_no_climb.get("stock_selector", {}).get("areas", {}).items():
        if "reef-zone" in k:
            v["priority"] = 4.0
    _write(BEH_OUT / "algae-no-climb.json", algae_no_climb)

    # Partner behaviors for CORAL RP & Coopertition opportunity study
    l1_sprinter = copy.deepcopy(cast_cyc)
    l1_sprinter["label"] = "CORAL RP partner (L1-L3 focus)"
    _write(BEH_OUT / "reef-l1-sprinter.json", l1_sprinter)

    proc_coop = copy.deepcopy(cast_cyc)
    proc_coop["label"] = "Coopertition PROCESSOR + REEF cycler"
    for k, v in proc_coop.get("stock_selector", {}).get("areas", {}).items():
        if "reef-zone" in k:
            v["priority"] = 3.2
    _write(BEH_OUT / "reef-processor-coop.json", proc_coop)

    # ALGAE-focused behavior for algae-net-vs-processor isolation
    algae_focus = copy.deepcopy(ind)
    algae_focus["label"] = "ALGAE REEF extraction + NET/PROCESSOR cycler"
    for k, v in algae_focus.get("stock_selector", {}).get("areas", {}).items():
        if "reef-zone" in k:
            v["priority"] = 4.0
    _write(BEH_OUT / "algae-cycler.json", algae_focus)

    # CORAL STATION route-isolation behavior (restricts pickup areas to CORAL STATION side)
    station_beh = copy.deepcopy(ind)
    station_beh["label"] = "CORAL STATION chute-feed cycler"
    station_beh["stock_selector"]["areas"] = {
        k: {**v, "priority": 3.5}
        for k, v in station_beh.get("stock_selector", {}).get("areas", {}).items()
        if "alliance-side-beyond-barge" in k
    }
    _write(BEH_OUT / "coral-station-cycler.json", station_beh)

    # Kit-cycler for partner presets: remove dead 2025 ferry_stock & window_open:false defend_zone, add clean fallback
    kit_cyc = json.loads((SEEDED_BEH / "kit-cycler.json").read_text(encoding="utf-8"))
    kit_cyc["behaviors"] = [
        b for b in kit_cyc.get("behaviors", []) if b.get("module") not in ("ferry_stock", "defend_zone")
    ]
    kit_cyc["behaviors"].append(
        {"module": "defend_zone", "priority": 0.6, "when": {"phases": ["DRIVER_OPERATED"]}, "params": {"pin_margin_frac": 0.78}}
    )
    _write(BEH_OUT / "kit-cycler.json", kit_cyc)
    for extra in ("ferry-feeder.json", "corridor-warden.json", "pin-defender.json"):
        _write(BEH_OUT / extra, json.loads((SEEDED_BEH / extra).read_text(encoding="utf-8")))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for c in (l4_express(), reef_and_net(), low_reef_sprinter(), reef_and_net_shallow()):
        _write(OUT / f"{c['id']}.json", c)
        print("wrote concept", c["id"])
    build_behaviors()
    print("wrote behaviors in", BEH_OUT)


if __name__ == "__main__":
    main()
