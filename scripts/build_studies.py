"""Write the three 2025 concept studies (agent-frc/concept-study@2) with sha256 pins.

  A  break-even: the three candidates and one-at-a-time sweeps of their deciding rates,
     in one context (mid partners, three mid opponents), seeds 1-4.
  B  partner versatility: the three candidates plus the mid reference robot across six
     partner sets (opponents fixed), seeds 1-3, lift over the mid reference.
  C  scenario break-even: CORAL intake ceiling swept for all candidates, seeds 1-4.

Run with any Python 3.14 after scripts/build_cast.py and scripts/build_concepts.py:
    python scripts/build_studies.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "experiments" / "concept-study"


def pin(path: Path) -> dict:
    return {"file": Path("../..", path.relative_to(ROOT)).as_posix(),
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


C = ROOT / "kickoff" / "concepts"
B = ROOT / "kickoff" / "cast" / "behaviors"
P = ROOT / "kickoff" / "cast" / "partners"

ROLES = [
    {"id": "l4-express", "basis": "Station-fed CORAL specialist that reaches L4 quickly.",
     "concept": C / "l4-express.json", "behavior": B / "reef-cycler.json"},
    {"id": "all-rounder", "basis": "CORAL on every level plus REEF ALGAE into the NET.",
     "concept": C / "all-rounder.json", "behavior": B / "reef-and-algae.json"},
    {"id": "low-reef-sprinter", "basis": "Fast L1-L3 CORAL cycler without an L4 stage.",
     "concept": C / "low-reef-sprinter.json", "behavior": B / "reef-cycler.json"},
]
REFERENCE = {"id": "mid-reference", "basis": "The cast's regional mid CORAL cycler, as a yardstick.",
             "concept": ROOT / "kickoff/cast/bots/mid-reef.json", "behavior": B / "reef-cycler.json"}

CONTEXT = {"id": "regional-mid", "scenario": "../../kickoff/scenario/reefscape.json", "slot": "B1",
           "basis": "Regional qualification on the native 2025 field: B2-B3 and R1-R3 are mid CORAL cyclers."}


def role(r):
    return {"id": r["id"], "basis": r["basis"], "concept": pin(r["concept"]), "behavior": pin(r["behavior"])}


def write(name, doc):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_bytes((json.dumps(doc, indent=1) + "\n").encode())


def main():
    write("study-a-break-even.json", {
        "schema": "agent-frc/concept-study@2", "id": "reefscape-2025-break-even", "side": "blue",
        "mode": "kinematic", "seeds": [1, 2, 3, 4],
        "kernelRevision": "8bd82dfef428e8c203dbe37a765f139448c4a141",
        "roles": [role(r) for r in ROLES], "contexts": [CONTEXT],
        "conceptSweeps": {"defaults": False, "axes": {
            "l4-express": [
                {"pointer": "/outputs/0/secondsPerPiece/value", "values": [2.0, 3.0, 4.5, 6.0]},
                {"pointer": "/inputs/0/secondsPerPiece/value", "values": [0.8, 1.2, 2.4]}],
            "all-rounder": [
                {"pointer": "/outputs/0/secondsPerPiece/value", "values": [2.4, 3.6, 5.0, 6.5]},
                {"pointer": "/outputs/1/secondsPerPiece/value", "values": [1.0, 2.0, 4.0]}],
            "low-reef-sprinter": [
                {"pointer": "/outputs/0/secondsPerPiece/value", "values": [1.2, 2.2, 3.4, 4.6]},
                {"pointer": "/drive/topSpeed/value", "values": [3.6, 4.8, 5.6]}],
        }},
    })
    write("study-b-partners.json", {
        "schema": "agent-frc/concept-study@2", "id": "reefscape-2025-partners", "side": "blue",
        "mode": "kinematic", "seeds": [1, 2, 3],
        "kernelRevision": "8bd82dfef428e8c203dbe37a765f139448c4a141",
        "roles": [role(r) for r in ROLES + [REFERENCE]], "contexts": [CONTEXT],
        "conceptSweeps": {"defaults": False, "axes": {}},
        "referenceCandidate": "mid-reference",
        "partnerSets": [
            {"id": "weak", "basis": "Two kit partners, rookie drivers", "ecosystem": pin(P / "weak.json")},
            {"id": "mid", "basis": "Two mid CORAL cyclers", "ecosystem": pin(P / "mid.json")},
            {"id": "strong", "basis": "Two strong all-rounders, elite drivers", "ecosystem": pin(P / "strong.json")},
            {"id": "mixed", "basis": "One strong, one kit", "ecosystem": pin(P / "mixed.json")},
            {"id": "algae-partner", "basis": "A mid CORAL cycler and an ALGAE specialist", "ecosystem": pin(P / "algae-partner.json")},
            {"id": "same-role", "basis": "Two copies of the focal concept (role overlap)", "sameAsFocal": True},
        ],
    })
    write("study-c-intake-ceiling.json", {
        "schema": "agent-frc/concept-study@2", "id": "reefscape-2025-intake-ceiling", "side": "blue",
        "mode": "kinematic", "seeds": [1, 2, 3, 4],
        "kernelRevision": "8bd82dfef428e8c203dbe37a765f139448c4a141",
        "roles": [role(r) for r in ROLES], "contexts": [CONTEXT],
        "conceptSweeps": {"defaults": False, "axes": {}},
        "scenarioSweeps": [
            {"id": "intake-ceiling", "kind": "rateLimitIntakePerS", "base": 2.0, "values": [0.25, 0.5],
             "basis": "Pieces per second any robot can take in, standing in for a slower CORAL STATION hand-off or defence at the station."},
        ],
    })
    print("studies written")


if __name__ == "__main__":
    main()
