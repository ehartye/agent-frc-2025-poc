"""Write the 2025 concept studies (agent-frc/concept-study@2), pinned by sha256.

  A  break-even: the three candidates, two deciding rates swept for each, seeds 1-4.
  B  partner versatility: the candidates and the seeded median cycler (reference) across
     the six seeded partner sets, seeds 1-3.
  C  supply break-even: the CORAL STATION feed interval swept for every candidate, seeds 1-4.

Every study plays the focal robot in B1 of kickoff/scenario/reefscape.json against three
seeded median cyclers. A and C give B1 the weak partner set (two rookie kit workhorses):
with median partners, five seeded median cyclers fill every BRANCH and use up the CORAL
supply, so the focal robot barely moves the margin. B varies the partners itself. Run after extend_scenario.py and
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
SEEDS = [1, 2, 3, 4]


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
WEAK = dict(CONTEXT, id="regional-weak-partners",
            basis="Regional qualification on the native 2025 field; B2-B3 are rookie kit workhorses, "
                  "R1-R3 seeded median cyclers.")


def role(r):
    return {"id": r["id"], "basis": r["basis"], "concept": pin(r["concept"]), "behavior": pin(r["behavior"])}


def study(sid, roles, seeds=SEEDS, context=None, **extra):
    context = context or dict(WEAK, ecosystem=pin(P / "weak.json"))
    doc = {"schema": "agent-frc/concept-study@2", "id": sid, "side": "blue", "mode": "kinematic",
           "seeds": seeds, "kernelRevision": KERNEL, "roles": [role(r) for r in roles], "contexts": [context],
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
                {"pointer": "/outputs/0/secondsPerPiece/value", "values": [0.4, 1.5, 3.0]},
                {"pointer": "/endgame/climbTime/value", "values": [4.0, 8.0, 14.0]}],
            "reef-and-net": [
                {"pointer": "/outputs/1/secondsPerPiece/value", "values": [0.6, 2.0, 4.0]},
                {"pointer": "/inputs/1/secondsPerPiece/value", "values": [0.6, 2.0, 4.0]}],
            "low-reef-sprinter": [
                {"pointer": "/drive/topSpeed/value", "values": [3.6, 4.3, 5.0]},
                {"pointer": "/inputs/0/secondsPerPiece/value", "values": [0.3, 1.0, 2.0]}],
        }}))
    # A2 widens the sweeps after A found no break-even inside its ranges: how slow can
    # reef-and-net handle ALGAE or place CORAL before l4-express catches it, and how fast
    # would l4-express have to drive to catch reef-and-net.
    write("study-a2-wide-break-even.json", study(
        "reefscape-2025-wide-break-even", ROLES,
        conceptSweeps={"defaults": False, "axes": {
            "reef-and-net": [
                {"pointer": "/inputs/1/secondsPerPiece/value", "values": [0.6, 6.0, 10.0, 15.0]},
                {"pointer": "/outputs/0/secondsPerPiece/value", "values": [0.45, 2.0, 4.0]}],
            "l4-express": [
                {"pointer": "/drive/topSpeed/value", "values": [4.4, 5.2, 6.0]}],
        }}))
    write("study-b-partners.json", study(
        "reefscape-2025-partners", ROLES + [REFERENCE], seeds=[1, 2, 3], context=CONTEXT,
        referenceCandidate="median-reference",
        partnerSets=[
            {"id": "weak", "basis": "Two kit workhorses, rookie drivers, no climb", "ecosystem": pin(P / "weak.json")},
            {"id": "mid", "basis": "Two median cyclers", "ecosystem": pin(P / "mid.json")},
            {"id": "strong", "basis": "Two strong CORAL and ALGAE cyclers (ALGAE release repaired to reach the NET), elite drivers", "ecosystem": pin(P / "strong.json")},
            {"id": "mixed", "basis": "One strong cycler, one kit workhorse", "ecosystem": pin(P / "mixed.json")},
            # The seeded ferry set is left out: 2025 has no ferry target, so its ferry feeder
            # just cycles and the set repeats "mid" match for match (first study B run).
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
