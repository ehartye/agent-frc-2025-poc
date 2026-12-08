"""Write the 2025 concept studies (agent-frc/concept-study@2), pinned by sha256.

  A  break-even: the three candidates, two deciding rates swept for each, seeds 1-2.
  B  partner versatility: the candidates and the seeded median cycler (reference) across
     the six seeded partner sets, seeds 1-2.
  C  supply break-even: the CORAL STATION feed interval swept for every candidate, seeds 1-2.

Every study plays the focal robot in B1 of kickoff/scenario/reefscape.json, where the
other five robots are seeded median cyclers that climb. Run after extend_scenario.py and
build_concepts.py:
    python scripts/build_studies.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments" / "concept-study"
KERNEL = "bb374cc43f2bc6d25daae05d3ebeaee505c95b23"
C = ROOT / "kickoff" / "concepts"
B = ROOT / "kickoff" / "cast" / "behaviors"
P = ROOT / "kickoff" / "cast" / "partners"
SEEDS = [1, 2]


def pin(path: Path) -> dict:
    return {"file": Path("../..", path.relative_to(ROOT)).as_posix(),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


ROLES = [
    {"id": "l4-express", "basis": "CORAL-only cycler with a fast elevator to L4 and a DEEP CAGE climb.",
     "concept": C / "l4-express.json", "behavior": B / "independent-cycler-climb.json"},
    {"id": "reef-and-net", "basis": "CORAL on every level plus REEF ALGAE into the NET, and a DEEP CAGE climb.",
     "concept": C / "reef-and-net.json", "behavior": B / "independent-cycler-climb.json"},
    {"id": "low-reef-sprinter", "basis": "Short, fast L1-L3 CORAL cycler with a DEEP CAGE climb.",
     "concept": C / "low-reef-sprinter.json", "behavior": B / "independent-cycler-climb.json"},
]
REFERENCE = {"id": "median-reference", "basis": "The seeded median cycler, as a yardstick.",
             "concept": ROOT / "kickoff/seeded-cast/bots/median-cycler.json",
             "behavior": B / "independent-cycler-climb.json"}
CONTEXT = {"id": "regional-mid", "scenario": "../../kickoff/scenario/reefscape.json", "slot": "B1",
           "basis": "Regional qualification on the native 2025 field; the other five robots are seeded median cyclers."}


def role(r):
    return {"id": r["id"], "basis": r["basis"], "concept": pin(r["concept"]), "behavior": pin(r["behavior"])}


def study(sid, roles, seeds=SEEDS, **extra):
    doc = {"schema": "agent-frc/concept-study@2", "id": sid, "side": "blue", "mode": "kinematic",
           "seeds": seeds, "kernelRevision": KERNEL, "roles": [role(r) for r in roles], "contexts": [CONTEXT],
           "conceptSweeps": {"defaults": False, "axes": {}}}
    doc.update(extra)
    return doc


def write(name, doc):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8", newline="\n")


def main():
    write("study-a-break-even.json", study(
        "reefscape-2025-break-even", ROLES,
        conceptSweeps={"defaults": False, "axes": {
            "l4-express": [
                {"pointer": "/outputs/0/place/liftRate/value", "values": [0.8, 1.4, 2.2]},
                {"pointer": "/drive/topSpeed/value", "values": [3.4, 3.9, 4.4]}],
            "reef-and-net": [
                {"pointer": "/outputs/1/secondsPerPiece/value", "values": [0.6, 1.5, 3.0]},
                {"pointer": "/inputs/1/secondsPerPiece/value", "values": [0.6, 1.5, 3.0]}],
            "low-reef-sprinter": [
                {"pointer": "/drive/topSpeed/value", "values": [3.8, 4.4, 5.0]},
                {"pointer": "/outputs/0/place/releaseHeight/max", "values": [1.30, 1.95]}],
        }}))
    write("study-b-partners.json", study(
        "reefscape-2025-partners", ROLES + [REFERENCE],
        referenceCandidate="median-reference",
        partnerSets=[
            {"id": "weak", "basis": "Two kit workhorses, rookie drivers, no climb", "ecosystem": pin(P / "weak.json")},
            {"id": "mid", "basis": "Two median cyclers", "ecosystem": pin(P / "mid.json")},
            {"id": "strong", "basis": "Two strong CORAL and ALGAE cyclers, elite drivers", "ecosystem": pin(P / "strong.json")},
            {"id": "mixed", "basis": "One strong cycler, one kit workhorse", "ecosystem": pin(P / "mixed.json")},
            {"id": "ferry", "basis": "A median cycler and a ferry feeder", "ecosystem": pin(P / "ferry.json")},
            {"id": "same-role", "basis": "Two copies of the focal concept (role overlap)", "sameAsFocal": True},
        ]))
    write("study-c-supply.json", study(
        "reefscape-2025-supply", ROLES,
        scenarioSweeps=[
            {"id": "station-interval", "kind": "staffedSupplyInterval", "base": 2.5, "values": [4.0, 6.0, 9.0],
             "basis": "Seconds between CORAL STATION drops per station (native 2.5 s); a slower human player or "
                      "a contested station."},
        ]))
    print("studies written")


if __name__ == "__main__":
    main()
