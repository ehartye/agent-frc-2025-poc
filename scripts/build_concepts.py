"""Write the three 2025 concept candidates under kickoff/concepts/.

Each is a frc-design-kernel/concept@1 bot for the same role (an alliance CORAL scorer that
starts from the CORAL STATIONS), with a different allocation of functions. Numbers are
premises, labelled `assumed`, set relative to the reference cast in scripts/build_cast.py.

Run with any Python 3.14: python scripts/build_concepts.py
"""

from __future__ import annotations

import json
from pathlib import Path

from build_cast import algae_in, body, coral_in, coral_place, drive, net_place, q, rng

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "kickoff" / "concepts"


def concept(cid, name, basis, max_h, drv, inputs, outputs, cap, mass, climb_s):
    return {
        "schema": "frc-design-kernel/concept@1", "id": cid, "name": name, "basis": basis,
        "body": body(max_h), "mass": mass, "drive": drv, "inputs": inputs,
        "storage": {"capacity": {k: q(v, "pieces", "G407: control at most 1 CORAL and 1 ALGAE") for k, v in cap.items()},
                    "transferTime": q(0.1, "s", "Funnel straight into the end effector")},
        "outputs": outputs, "concurrency": {"intakeWhileScoring": False},
        # Rehearsal pays no CAGE points in 0.169.0 and caps any climb at 2 s, so the endgame is
        # recorded here for the handoff and priced in experiments/concept-study/cage.md.
        "endgame": {"climbTime": q(climb_s, "s", "Deep CAGE climb from approach to suspended"),
                    "reachHeight": q(0.9, "m", "Hook height on the CAGE")},
    }


CONCEPTS = {
    "l4-express": concept(
        "l4-express", "L4 express",
        "Station-fed CORAL only, a fast two-stage elevator to L4 and a deep CAGE climber. Gives up ALGAE.",
        1.95, drive(4.4, 5.0, 450, "Swerve at about 80% of a 16 ft/s module's free speed"),
        [coral_in(1.2)], [coral_place(3.0, 0.93, 0.3, 1.85)], {"coral": 1},
        rng(45.0, 50.0, "kg", "86-96% of the 52.16 kg R103 limit: elevator, climber, light end effector"), 6.0),
    "all-rounder": concept(
        "all-rounder", "CORAL and ALGAE all-rounder",
        "CORAL on L1-L4 plus an ALGAE roller that clears the REEF and throws into the NET. Heavier, slower to place.",
        2.1, drive(4.2, 4.0, 400, "Heavier swerve, same modules"),
        [coral_in(1.4), algae_in(1.4)], [coral_place(3.6, 0.92, 0.3, 1.85), net_place(2.0, 0.88)],
        {"coral": 1, "algae": 1},
        rng(48.0, 52.0, "kg", "92-100% of the 52.16 kg R103 limit: two end effectors on one elevator"), 7.0),
    "low-reef-sprinter": concept(
        "low-reef-sprinter", "Low-reef sprinter",
        "Short single-stage pivot for L1-L3 only, quicker placement and a lighter, faster chassis. Gives up L4.",
        1.3, drive(4.8, 6.0, 540, "Light swerve at about 80% of an 18 ft/s module's free speed"),
        [coral_in(1.0)], [coral_place(2.2, 0.95, 0.3, 1.25)], {"coral": 1},
        rng(38.0, 44.0, "kg", "73-84% of the 52.16 kg R103 limit: no elevator stage"), 5.0),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for cid, doc in CONCEPTS.items():
        (OUT / f"{cid}.json").write_bytes((json.dumps(doc, indent=1) + "\n").encode())
    print("concepts written:", ", ".join(CONCEPTS))


if __name__ == "__main__":
    main()
