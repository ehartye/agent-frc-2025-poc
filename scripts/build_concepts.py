"""Write the three 2025 concept candidates (frc-design-kernel/concept@1).

Each candidate starts from the project cast's median cycler (the seeded one with its CORAL
reach repaired), so it shares the cast's calibration, and changes only what defines its role. Every changed value is labelled
"assumed" and gives its basis. Target heights come from kickoff/scenario/reefscape.json:
L1 TROUGH 0.46 m, L2 0.81 m, L3 1.21 m, L4 1.83 m, NET 2.20 m.

    python scripts/build_concepts.py
Writes kickoff/concepts/{l4-express,reef-and-net,low-reef-sprinter}.json.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "kickoff" / "cast" / "bots" / "median-cycler.json").read_text(encoding="utf-8"))
OUT = ROOT / "kickoff" / "concepts"


def q(value, unit, basis):
    return {"value": value, "unit": unit, "label": "assumed", "basis": basis}


def band(lo, hi, unit, basis):
    return {"min": lo, "max": hi, "unit": unit, "label": "assumed", "basis": basis}


def concept(cid, name, basis):
    c = copy.deepcopy(BASE)
    c.update({"id": cid, "name": name, "basis": basis})
    return c


def l4_express():
    c = concept("l4-express", "L4 Express",
                "CORAL-only cycler with a fast two-stage elevator that reaches L4, and a DEEP CAGE climb.")
    c["body"]["maxHeight"] = q(2.05, "m", "Two-stage elevator carriage clears the L4 BRANCH (1.83 m) with margin")
    out = c["outputs"][0]
    out["place"]["releaseHeight"] = band(0.40, 1.95, "m", "Coral end effector from L1 TROUGH to above L4")
    out["place"]["liftRate"] = q(2.2, "m/s", "Two-stage continuous elevator, about 0.8 s floor to L4")
    out["secondsPerPiece"] = q(0.40, "s", "Seeded placement cadence with a dedicated coral roller")
    c["drive"]["topSpeed"] = q(4.4, "m/s", "Seeded median swerve; the tall elevator limits harder acceleration")
    c["endgame"] = {"climbTime": q(4.0, "s", "DEEP CAGE winch climb after a latch"),
                    "reachHeight": q(0.75, "m", "Seeded endgame reach height")}
    c["mass"].update({"min": 46.0, "max": 51.0, "basis": "Elevator, climber and swerve: 88-98% of the 52.16 kg limit"})
    return c


def reef_and_net():
    c = concept("reef-and-net", "Reef and Net",
                "CORAL on every level plus REEF ALGAE pulled and placed in the NET, and a DEEP CAGE climb.")
    c["body"]["maxHeight"] = q(2.35, "m", "Elevator carriage reaches over the NET (2.20 m)")
    c["inputs"].append({
        "id": "algae-in", "face": "front", "pieces": ["algae"],
        "width": q(0.45, "m", "Algae arm aperture between the coral rollers"),
        "extension": q(0.20, "m", "Algae arm deploys past the bumper to the REEF"),
        "headingTolerance": q(30.0, "deg", "Square up to the REEF face"),
        "secondsPerPiece": q(0.6, "s", "Pull an ALGAE off the REEF"),
        "requiresStop": True,
        "acquireHeight": band(0.0, 1.45, "m", "Floor ALGAE and both REEF ALGAE heights (1.05 m and 1.35 m)"),
    })
    c["storage"]["capacity"]["algae"] = q(1.0, "pieces", "One ALGAE in the arm alongside one CORAL")
    out = c["outputs"][0]
    out["place"]["releaseHeight"] = band(0.40, 1.95, "m", "Coral end effector from L1 TROUGH to above L4")
    out["place"]["liftRate"] = q(1.8, "m/s", "Shared elevator carries the heavier algae arm")
    c["outputs"].append({
        "id": "net-out", "face": "front", "kind": "place", "pieces": ["algae"],
        "secondsPerPiece": q(0.6, "s", "Algae arm flick into the NET"),
        "requiresStop": True,
        "successFraction": q(0.92, "1", "NET placement from the BARGE line"),
        "place": {"standOff": band(0.05, 0.35, "m", "Robot against its side of the BARGE"),
                  "headingTolerance": q(15.0, "deg", "Square to the BARGE"),
                  "releaseHeight": band(0.30, 2.30, "m", "Arm lifts ALGAE over the NET (2.20 m)"),
                  "liftRate": q(1.8, "m/s", "Shared elevator")},
    })
    c["drive"]["topSpeed"] = q(4.2, "m/s", "Heavier robot with two mechanisms on the elevator")
    c["endgame"] = {"climbTime": q(4.5, "s", "DEEP CAGE winch climb; extra mass slows it"),
                    "reachHeight": q(0.75, "m", "Seeded endgame reach height")}
    c["mass"].update({"min": 47.0, "max": 51.5, "basis": "Two mechanisms, climber and swerve: 90-99% of the 52.16 kg limit"})
    return c


def low_reef_sprinter():
    c = concept("low-reef-sprinter", "Low Reef Sprinter",
                "Short, light CORAL cycler that places on L1-L3 only, drives fastest and takes a DEEP CAGE.")
    c["body"]["maxHeight"] = q(1.40, "m", "Single-stage lift clears L3 (1.21 m) but not L4 (1.83 m)")
    out = c["outputs"][0]
    out["place"]["releaseHeight"] = band(0.40, 1.30, "m", "Coral end effector from L1 TROUGH to L3")
    out["place"]["liftRate"] = q(1.6, "m/s", "Single-stage lift, short travel")
    out["secondsPerPiece"] = q(0.35, "s", "Low, stable placement")
    c["drive"]["topSpeed"] = q(5.0, "m/s", "Low centre of mass allows a faster gearing")
    c["drive"]["accel"] = q(5.5, "m/s2", "Low centre of mass resists tipping")
    c["endgame"] = {"climbTime": q(4.0, "s", "DEEP CAGE winch climb after a latch"),
                    "reachHeight": q(0.75, "m", "Seeded endgame reach height")}
    c["mass"].update({"min": 40.0, "max": 46.0, "basis": "No tall elevator: 77-88% of the 52.16 kg limit"})
    return c


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for c in (l4_express(), reef_and_net(), low_reef_sprinter()):
        (OUT / f"{c['id']}.json").write_text(json.dumps(c, indent=2) + "\n", encoding="utf-8", newline="\n")
        print("wrote", c["id"])


if __name__ == "__main__":
    main()
