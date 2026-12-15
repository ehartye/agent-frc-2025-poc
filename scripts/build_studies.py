"""Write the 2025 REEFSCAPE concept-study files (agent-frc/concept-study@2), pinned by sha256.

Studies written under kickoff/studies/:
  - solo-scoring: 3D solo foundation study (B1 solo, 3 seeds, physics3d --strict-qc)
  - reef-levels-coral-rp: 3D Reef L1-L4 & CORAL/Coopertition RP opportunity study
  - algae-net-vs-processor: 3D ALGAE NET vs PROCESSOR + human return opportunity study
  - barge-climb-levels: 3D Shallow (1.375 m) vs Deep (0.689 m) vs Park & BARGE RP study
  - coral-station-routes: 3D CORAL STATION human-chute delivery & QC study
  - ranking: multi-seed comparative ranking (weak, mid, strong-opponents)
  - break-even: deciding parameter sweeps (weak, mid)
  - partners: partner versatility across weak, mid, strong, mixed, same-role
  - supply: CORAL STATION drop interval sweep (weak partners)

Run with Python >= 3.14:
    python scripts/build_studies.py
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDIES = ROOT / "kickoff" / "studies"
KERNEL = "2418630d644f0159671d6830879f1d8c727abe6e"
SECONDS = 156


def pin(rel: str) -> dict:
    path = (STUDIES / rel).resolve()
    return {
        "file": rel,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def role(rid: str, concept_rel: str, behavior_rel: str, basis: str) -> dict:
    return {
        "id": rid,
        "basis": basis,
        "concept": pin(concept_rel),
        "behavior": pin(behavior_rel),
    }


def write_study(sid: str, basis: str, roles: list[dict], contexts: list[dict], seeds: list[int], **extra) -> None:
    doc = {
        "schema": "agent-frc/concept-study@2",
        "id": sid,
        "basis": basis,
        "side": "blue",
        "mode": "kinematic",
        "seconds": SECONDS,
        "seeds": seeds,
        "kernelRevision": KERNEL,
        "roles": roles,
        "contexts": contexts,
        "conceptSweeps": {"defaults": False, "axes": {}},
    }
    doc.update(extra)
    STUDIES.mkdir(parents=True, exist_ok=True)
    (STUDIES / f"{sid}.json").write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("wrote", sid)


CANDIDATES = [
    ("l4-express", "../concepts/l4-express.json", "../behaviors/independent-cycler.json",
     "CORAL-only cycler with a fast two-stage elevator to L4 (1.83 m) and a DEEP CAGE climb."),
    ("reef-and-net", "../concepts/reef-and-net.json", "../behaviors/independent-cycler.json",
     "CORAL on every level plus REEF ALGAE placed in the NET/PROCESSOR, and a DEEP CAGE climb."),
    ("low-reef-sprinter", "../concepts/low-reef-sprinter.json", "../behaviors/independent-cycler.json",
     "Short, light, fast L1-L3 CORAL cycler with a DEEP CAGE climb."),
]
REFERENCE = (
    "median-reference",
    "../cast/bots/median-cycler.json",
    "../behaviors/independent-cycler.json",
    "The project cast's repaired median cycler (L4 reach, 1 CORAL, DEEP CAGE), as a yardstick.",
)

SOLO_CTX = {
    "id": "solo",
    "scenario": "../scenario/solo-scenario.json",
    "slot": "B1",
    "basis": "Solo B1 capability evaluation on the full native 2025 field with no partners or opponents.",
}
REGIONAL_MID = {
    "id": "regional-mid",
    "scenario": "../scenario/reefscape.json",
    "slot": "B1",
    "basis": "Regional qualification on the native 2025 field; B2-B3 and R1-R3 are repaired median cyclers.",
}
REGIONAL_WEAK = {
    "id": "regional-weak-partners",
    "scenario": "../scenario/reefscape.json",
    "slot": "B1",
    "ecosystem": pin("../cast/partners/weak.json"),
    "basis": "Regional qualification with two rookie kit workhorse partners (B2-B3); RED is three median cyclers.",
}
STRONG_OPPONENTS = {
    "id": "strong-opponents",
    "scenario": "../scenario/reefscape.json",
    "slot": "B1",
    "ecosystem": pin("../cast/ecosystems/strong-red.json"),
    "basis": "Same median BLUE partners; RED is three championship cyclers (L4 + NET) with elite drivers.",
}


def _roles(include_ref: bool = True) -> list[dict]:
    base = [role(*c) for c in CANDIDATES]
    return base + ([role(*REFERENCE)] if include_ref else [])


def solo_scoring() -> None:
    write_study(
        "solo-scoring",
        "3D MuJoCo solo-robot scoring capability study (B1 only, full native 2025 field, seeds 1-3). "
        "Verifies L1-L4 (maxPieces=1), NET, PROCESSOR, DEEP CAGE, human-player QC, and expected-vs-actual parity.",
        _roles(True),
        [SOLO_CTX],
        [1, 2, 3],
        referenceCandidate="median-reference",
        mode="physics3d",
        solo=True,
        strictQc=True,
    )


def reef_levels_coral_rp() -> None:
    opp_roles = [role(*c) for c in CANDIDATES]
    ctxs = [
        SOLO_CTX,
        {
            "id": "reef-coral-rp",
            "scenario": "../scenario/scenario-reef-coral-rp.json",
            "slot": "B1",
            "basis": "6-bot match where B2 covers L1-L3 and B3 runs Coopertition PROCESSOR + REEF toward CORAL RP.",
        },
    ]
    write_study(
        "reef-levels-coral-rp",
        "3D MuJoCo study of Reef L1-L4 scoring value, 12-branch capacity saturation, Coopertition, and CORAL RP.",
        opp_roles,
        ctxs,
        [1, 2],
        referenceCandidate="l4-express",
        mode="physics3d",
        strictQc=True,
        packAllContexts=True,
    )


def algae_net_vs_processor() -> None:
    opp_roles = [
        role("reef-and-net", "../concepts/reef-and-net.json", "../behaviors/algae-cycler.json",
             "ALGAE-focused Reef-and-Net extracting REEF ALGAE for NET or PROCESSOR (+ CORAL return)."),
        role("l4-express", "../concepts/l4-express.json", "../behaviors/independent-cycler.json",
             "CORAL-only L4 Express baseline for opportunity-cost comparison against ALGAE diversion."),
    ]
    ctxs = [
        {
            "id": "net-priority",
            "scenario": "../scenario/solo-scenario.json",
            "slot": "B1",
            "basis": "Solo native priority (NET 4.5 > PROCESSOR 3.5): ALGAE scored in NET without opponent feed.",
        },
        {
            "id": "processor-priority",
            "scenario": "../scenario/scenario-algae-processor.json",
            "slot": "B1",
            "basis": "Solo PROCESSOR priority (6.0 > NET 2.5): exercises PROCESSOR opening & human CORAL replenishment.",
        },
    ]
    write_study(
        "algae-net-vs-processor",
        "3D MuJoCo study of ALGAE extraction, NET vs PROCESSOR scoring, and native afterScore station replenishment.",
        opp_roles,
        ctxs,
        [1, 2],
        referenceCandidate="l4-express",
        mode="physics3d",
        strictQc=True,
        packAllContexts=True,
    )


def barge_climb_levels() -> None:
    climb_roles = [
        role("l4-express-deep", "../concepts/l4-express.json", "../behaviors/independent-cycler.json",
             "L4 Express executing DEEP CAGE climb (0.689 m, award.deep-cage, 12 pts)."),
                role("reef-and-net-shallow", "../concepts/reef-and-net-shallow.json", "../behaviors/shallow-climb-cycler.json",
             "Reef-and-Net reaching the 1.375 m SHALLOW CAGE slot (thing.cage blue 2) with 1.38 m reach."),
        role("l4-express-no-climb", "../concepts/l4-express.json", "../behaviors/no-climb-cycler.json",
             "L4 Express skipping endgame climb to keep cycling CORAL through match end."),
    ]
    ctxs = [
        {
            "id": "solo",
            "scenario": "../scenario/scenario-barge-solo.json",
            "slot": "B1",
            "basis": "Solo B1 endgame comparison across Deep Cage (0.689 m), Shallow Cage (1.375 m), and pure cycling.",
        },
        {
            "id": "alliance-barge-rp",
            "scenario": "../scenario/scenario-barge-alliance.json",
            "slot": "B1",
            "basis": "6-bot alliance match testing whether B1 + B2 climbs reach BARGE RP (>= 16 pts).",
        },
    ]
    write_study(
        "barge-climb-levels",
        "3D MuJoCo study of BARGE endgame options (Deep 0.689 m vs Shallow 1.375 m vs skip-climb) and BARGE RP.",
        climb_roles,
        ctxs,
        [1, 2],
        referenceCandidate="l4-express-no-climb",
        mode="physics3d",
        strictQc=True,
        packAllContexts=True,
    )


def coral_station_routes() -> None:
    st_roles = [
        role("l4-express", "../concepts/l4-express.json", "../behaviors/coral-station-cycler.json",
             "L4 Express cycling human-dropped CORAL from CORAL STATION chutes."),
        role("low-reef-sprinter", "../concepts/low-reef-sprinter.json", "../behaviors/coral-station-cycler.json",
             "Low Reef Sprinter cycling CORAL STATION chutes at 5.0 m/s."),
        role("median-reference", "../cast/bots/median-cycler.json", "../behaviors/coral-station-cycler.json",
             "Median Reference cycling CORAL STATION chutes with baseline swerve."),
    ]
    ctxs = [
        {
            "id": "chute-feed",
            "scenario": "../scenario/scenario-coral-station.json",
            "slot": "B1",
            "basis": "Isolates CORAL STATION chute feeding (no floor CORAL marks) with aligned human players.",
        },
        SOLO_CTX,
    ]
    write_study(
        "coral-station-routes",
        "3D MuJoCo study of CORAL STATION human-chute delivery routes and human-player QC invariants.",
        st_roles,
        ctxs,
        [1, 2],
        referenceCandidate="l4-express",
        mode="physics3d",
        strictQc=True,
        packAllContexts=True,
    )


def ranking() -> None:
    write_study(
        "ranking",
        "Comparative ranking of the three 2025 candidates against the repaired median reference across "
        "weak-partners, mid-partners, and strong-opponents over six seeds, gated by solo-scoring foundation.",
        _roles(True),
        [REGIONAL_WEAK, REGIONAL_MID, STRONG_OPPONENTS],
        [1, 2, 3, 4, 5, 6],
        referenceCandidate="median-reference",
        soloFoundation=["../results/solo-scoring.json"],
        requireSoloFoundation=True,
        strictQc=True,
    )


def break_even() -> None:
    write_study(
        "break-even",
        "Break-even parameter sweeps (elevator liftRate, climbTime, ALGAE intake/NET cadence, topSpeed, CORAL cadence) "
        "in weak and mid partner contexts (seeds 1-2), gated by solo foundation.",
        _roles(True),
        [REGIONAL_WEAK, REGIONAL_MID],
        [1, 2],
        referenceCandidate="median-reference",
        soloFoundation=["../results/solo-scoring.json"],
        requireSoloFoundation=True,
        strictQc=True,
        conceptSweeps={
            "defaults": False,
            "axes": {
                "l4-express": [
                    {"pointer": "/outputs/0/place/liftRate/value", "values": [0.7, 1.4, 2.2]},
                    {"pointer": "/endgame/climbTime/value", "values": [4.0, 5.0, 6.0]},
                ],
                "reef-and-net": [
                    {"pointer": "/inputs/1/secondsPerPiece/value", "values": [0.6, 2.0, 4.0, 5.5]},
                    {"pointer": "/outputs/1/secondsPerPiece/value", "values": [0.6, 2.0, 4.0, 5.5]},
                ],
                "low-reef-sprinter": [
                    {"pointer": "/drive/topSpeed/value", "values": [3.6, 4.3, 5.0]},
                    {"pointer": "/outputs/0/secondsPerPiece/value", "values": [0.35, 1.5, 3.0]},
                ],
            },
        },
    )


def partners() -> None:
    write_study(
        "partners",
        "Partner versatility across weak, mid (base), strong, mixed, and same-role BLUE pairings (seeds 1-4), "
        "gated by solo foundation.",
        _roles(True),
        [REGIONAL_MID],
        [1, 2, 3, 4],
        referenceCandidate="median-reference",
        soloFoundation=["../results/solo-scoring.json"],
        requireSoloFoundation=True,
        strictQc=True,
        partnerSets=[
            {"id": "weak", "basis": "Two rookie kit workhorses (no L4, no climb)", "ecosystem": pin("../cast/partners/weak.json")},
            {"id": "strong", "basis": "Two elite strong CORAL and ALGAE cyclers", "ecosystem": pin("../cast/partners/strong.json")},
            {"id": "mixed", "basis": "One strong cycler, one kit workhorse", "ecosystem": pin("../cast/partners/mixed.json")},
            {"id": "same-role", "basis": "Two copies of the focal concept (role overlap)", "sameAsFocal": True},
        ],
    )


def supply() -> None:
    write_study(
        "supply",
        "CORAL STATION drop interval sensitivity (native 2.1 s vs 4.0/6.0/9.0 s) with weak partners (seeds 1-4), "
        "gated by solo foundation.",
        _roles(True),
        [REGIONAL_WEAK],
        [1, 2, 3, 4],
        referenceCandidate="median-reference",
        soloFoundation=["../results/solo-scoring.json"],
        requireSoloFoundation=True,
        strictQc=True,
        scenarioSweeps=[
            {
                "id": "station-interval",
                "kind": "staffedSupplyInterval",
                "base": 2.1,
                "values": [4.0, 6.0, 9.0],
                "basis": "Seconds between CORAL STATION drops per station (native 2.1 s): slower human player or contested station.",
            }
        ],
    )


ALL_BUILDERS = (
    solo_scoring,
    reef_levels_coral_rp,
    algae_net_vs_processor,
    barge_climb_levels,
    coral_station_routes,
    ranking,
    break_even,
    partners,
    supply,
)


if __name__ == "__main__":
    names = sys.argv[1:] or [fn.__name__ for fn in ALL_BUILDERS]
    for name in names:
        globals()[name]()
