"""Write the 2025 concept studies (agent-frc/concept-study@2), pinned by sha256.

  A  break-even: the three candidates, two deciding rates swept for each, in two contexts:
     weak partners (two rookie kit workhorses) and mid partners (two median cyclers). Seeds 1-6.
  B  partner versatility: the candidates and the cast's median cycler (reference) across
     five partner sets. Seeds 1-4.
  C  supply break-even: the CORAL STATION drop interval swept for every candidate, weak
     partners. Seeds 1-6.

The focal robot plays B1 of kickoff/scenario/reefscape.json against three median cyclers.
The seeded ferry set is left out: 2025 has no ferry target, so its feeder only cycles.
Run after build_scenario.py, build_graph.py and build_concepts.py:
    python scripts/build_studies.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments" / "concept-study"
KERNEL = "bd608d1046a208a0a5c50d6d10b6d6a8c8f57f1e"
C = ROOT / "kickoff" / "concepts"
BEH = ROOT / "kickoff" / "seeded-cast" / "behaviors" / "independent-cycler.json"
P = ROOT / "kickoff" / "cast" / "partners"


def pin(path: Path) -> dict:
    return {"file": Path("../..", path.relative_to(ROOT)).as_posix(),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


ROLES = [
    {"id": "l4-express", "basis": "CORAL-only cycler with a fast elevator to L4 and a DEEP CAGE climb.",
     "concept": C / "l4-express.json"},
    {"id": "reef-and-net", "basis": "CORAL on every level plus ALGAE into the NET, and a DEEP CAGE climb.",
     "concept": C / "reef-and-net.json"},
    {"id": "low-reef-sprinter", "basis": "Short, fast L1-L3 CORAL cycler with a DEEP CAGE climb.",
     "concept": C / "low-reef-sprinter.json"},
]
REFERENCE = {"id": "median-reference", "basis": "The cast's median cycler, as a yardstick.",
             "concept": ROOT / "kickoff/cast/bots/median-cycler.json"}
SCENARIO = "../../kickoff/scenario/reefscape.json"
BASIS = "Regional qualification on the native 2025 field; R1-R3 are median cyclers; "
MID = {"id": "regional-mid", "scenario": SCENARIO, "slot": "B1", "basis": BASIS + "B2-B3 are median cyclers."}
WEAK = {"id": "regional-weak-partners", "scenario": SCENARIO, "slot": "B1",
        "basis": BASIS + "B2-B3 are rookie kit workhorses.", "ecosystem": pin(P / "weak.json")}


def role(r):
    return {"id": r["id"], "basis": r["basis"], "concept": pin(r["concept"]), "behavior": pin(BEH)}


def study(sid, roles, seeds, contexts, **extra):
    doc = {"schema": "agent-frc/concept-study@2", "id": sid, "side": "blue", "mode": "kinematic",
           "seeds": seeds, "kernelRevision": KERNEL, "roles": [role(r) for r in roles], "contexts": contexts,
           "conceptSweeps": {"defaults": False, "axes": {}}}
    doc.update(extra)
    return doc


def write(name, doc):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8", newline="\n")


def main():
    write("study-a-break-even.json", study(
        "reefscape-2025-break-even", ROLES, [1, 2, 3, 4, 5, 6], [WEAK, MID],
        conceptSweeps={"defaults": False, "axes": {
            "l4-express": [
                {"pointer": "/outputs/0/place/liftRate/value", "values": [0.7, 1.4, 2.2]},
                {"pointer": "/endgame/climbTime/value", "values": [4.0, 9.0, 14.0]}],
            "reef-and-net": [
                {"pointer": "/inputs/1/secondsPerPiece/value", "values": [0.6, 3.0, 6.0, 10.0]},
                {"pointer": "/outputs/1/secondsPerPiece/value", "values": [0.6, 3.0, 6.0]}],
            "low-reef-sprinter": [
                {"pointer": "/drive/topSpeed/value", "values": [3.6, 4.3, 5.0]},
                {"pointer": "/outputs/0/secondsPerPiece/value", "values": [0.35, 1.5, 3.0]}],
        }}))
    write("study-b-partners.json", study(
        "reefscape-2025-partners", ROLES + [REFERENCE], [1, 2, 3, 4], [MID],
        referenceCandidate="median-reference",
        partnerSets=[
            {"id": "weak", "basis": "Two rookie kit workhorses (no L4, no climb)", "ecosystem": pin(P / "weak.json")},
            {"id": "mid", "basis": "Two median cyclers", "ecosystem": pin(P / "mid.json")},
            {"id": "strong", "basis": "Two elite strong CORAL and ALGAE cyclers", "ecosystem": pin(P / "strong.json")},
            {"id": "mixed", "basis": "One strong cycler, one kit workhorse", "ecosystem": pin(P / "mixed.json")},
            {"id": "same-role", "basis": "Two copies of the focal concept (role overlap)", "sameAsFocal": True},
        ]))
    write("study-c-supply.json", study(
        "reefscape-2025-supply", ROLES, [1, 2, 3, 4, 5, 6], [WEAK],
        scenarioSweeps=[
            {"id": "station-interval", "kind": "staffedSupplyInterval", "base": 2.5, "values": [4.0, 6.0, 9.0],
             "basis": "Seconds between CORAL STATION drops per station (native 2.5 s): a slower human "
                      "player or a contested station."},
        ]))
    print("studies written")


if __name__ == "__main__":
    main()
