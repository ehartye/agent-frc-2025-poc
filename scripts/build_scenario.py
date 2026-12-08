"""Build the project's 2025 scenario from the seeded starter (Agent FRC 0.175.0; unchanged for 0.176.0).

The seeded starter lists every elevated solid as a place target: REEF BRANCHES and the
TROUGH, but also CAGES, ANCHORS, CAGE chains, CORAL marks, REEF pipes, the REEF base and the
human starting line, all at priority 1 and for any piece. Seeded robots then spend most of
their CORAL on supports the referee never pays. This script keeps the seeded scenario and
changes only its targets:

- keep the paying supports: BRANCH L2-L4 copies, the TROUGH (L1), the NET and the PROCESSOR
  opening;
- give each the piece it scores and a priority by its value (PREMISES).

It also writes a repaired copy of the seeded cast under kickoff/cast:

- the seeded median and strong cyclers release CORAL at most 1.792 m, under the seeded L4
  targets (1.829 m), so no seeded robot ever scores L4: their CORAL release reaches 1.90 m;
- the seeded strong cycler takes ALGAE it can only score in the NET (2.20 m), but releases
  ALGAE at most 1.867 m, so it holds that ALGAE for the rest of the match: its ALGAE release
  reaches 2.30 m;
- the kit workhorse is unchanged (it is meant not to reach L4);
- partner sets and alliances point at the repaired bots and the seeded behaviors.

Run with any Python 3.14:
    python scripts/build_scenario.py [--graph seeded|dense]
Writes kickoff/scenario/reefscape.json and kickoff/cast/.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEEDED = ROOT / "kickoff" / "seeded-cast"
OUT = ROOT / "kickoff" / "scenario"

PREMISES = {
    # Target priority by paid value per piece in TELEOP: L4 5, L3 4, L2 3, L1 2, NET 4, PROCESSOR 6
    # (the PROCESSOR also gives the opponent an ALGAE to score, so it ranks below the NET).
    "priorities": {"thing.branch-l4": 4.0, "thing.branch-l3": 3.0, "thing.branch-l2": 2.0,
                   "thing.trough": 1.0, "thing.net": 2.5, "thing.processor-opening": 2.0},
    "pieces": {"thing.branch-l4": "piece.coral", "thing.branch-l3": "piece.coral",
               "thing.branch-l2": "piece.coral", "thing.trough": "piece.coral",
               "thing.net": "piece.algae", "thing.processor-opening": "piece.algae"},
}


CAST = ROOT / "kickoff" / "cast"
REPAIRS = {  # bot -> {piece: (release max m, body maxHeight m)}
    "median-cycler.json": {"coral": (1.90, 1.95)},
    "strong-cycler.json": {"coral": (1.90, 2.35), "algae": (2.30, 2.35)},
}


def _write(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n")


def build_cast() -> None:
    for bot in (SEEDED / "bots").glob("*.json"):
        data = json.loads(bot.read_text(encoding="utf-8"))
        for piece, (release, height) in REPAIRS.get(bot.name, {}).items():
            out = next(o for o in data["outputs"] if piece in o["pieces"])
            out["place"]["releaseHeight"].update(max=release, basis=f"Project repair: reach the seeded {piece.upper()} targets")
            data["body"]["maxHeight"].update(value=max(height, data["body"]["maxHeight"]["value"]),
                                             basis="Project repair: carriage reaches the release height")
        _write(CAST / "bots" / bot.name, data)
    for folder, key in (("alliances", "members"), ("partners", "slots")):
        for src in (SEEDED / folder).glob("*.json"):
            data = json.loads(src.read_text(encoding="utf-8"))
            members = data[key].values() if isinstance(data[key], dict) else data[key]
            for m in members:
                m["bot"] = f"../bots/{Path(m['bot']).name}"
                m["behavior"] = f"../../seeded-cast/behaviors/{Path(m['behavior']).name}"
            _write(CAST / folder / src.name, data)


def build(graph: str) -> dict:
    seeded = json.loads((SEEDED / "scenario.json").read_text(encoding="utf-8"))
    scenario = dict(seeded)
    targets = {}
    for al, raw in seeded["scoringTargets"].items():
        kept = []
        for t in raw if isinstance(raw, list) else [raw]:
            key = t.get("supportKey") or t.get("openingKey")
            row = key.split()[0]
            if row not in PREMISES["priorities"]:
                continue
            t = dict(t, priority=PREMISES["priorities"][row], pieceKinds=[PREMISES["pieces"][row]])
            if row.startswith("thing.branch"):
                t["maxPieces"] = 1
            kept.append(t)
        targets[al] = kept
    scenario.update({
        "id": "reefscape-2025-regional",
        "title": "REEFSCAPE 2025 regional qualification match",
        "scope": "Seeded starter with only the paying REEF, NET and PROCESSOR targets",
        "scoringTargets": targets,
        "projectPremises": PREMISES,
        "corridorGraph": "../seeded-cast/corridor-graph.json" if graph == "seeded" else "corridor-graph.json",
        "robots": [dict(r, bot=f"../cast/bots/{Path(r['bot']).name}", behavior=f"../seeded-cast/{r['behavior']}")
                   for r in seeded["robots"]],
    })
    return scenario


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--graph", choices=("seeded", "dense"), default="seeded")
    args = ap.parse_args()
    build_cast()
    scenario = build(args.graph)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "reefscape.json").write_text(json.dumps(scenario, indent=1) + "\n", encoding="utf-8", newline="\n")
    print({al: len(t) for al, t in scenario["scoringTargets"].items()}, "targets;", args.graph, "graph")


if __name__ == "__main__":
    main()
