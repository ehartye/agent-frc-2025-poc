# REEFSCAPE 2025 robot project

A design-first FRC project for the `2025` game **REEFSCAPE**, refreshed on kernel `a52d8fc8b7bbe454fcaf7cacadb247ecffe8efa3`.

**Where it stands:** **conceptual design refreshed — `#1 reef-and-net` leads `ranking` (`+20.83` mean margin, `4.00` RP) and passes `solo-scoring` `12/12` in 3D MuJoCo (`soloExpectation.allPassed: true`).** Three primary candidates (`reef-and-net`, `l4-express`, `low-reef-sprinter`), the `reef-and-net-shallow` endgame variant, and `median-reference` pass `concept:check` (`5/5` `valid: true`) and are evaluated across `9` studies and `28` packed 3D MuJoCo replays in the showcase.

- [Strategy brief (provisional role)](kickoff/strategy.md)
- [Concept of operations](kickoff/conops.md)
- [Conceptual design: candidate pool, 3D opportunity studies, ranking & sweeps](kickoff/conceptual-design.md)
- [Solo 3D expected-vs-actual audit (`soloExpectation.allPassed: true`)](kickoff/solo-evaluation.md)
- [Interactive conceptual showcase](docs/concept/index.html) ([published site](https://ehartye.github.io/agent-frc-2025-poc/))
- [Workflow index](docs/workflow.md)

## How the evidence was produced

1. **Project scenarios ([`scripts/build_scenario.py`](scripts/build_scenario.py)):** builds the `7` scenarios in `kickoff/scenario/` from the native 2025 field geometry (`6` `CORAL` + `6` `ALGAE` field marks, `12` `REEF` `ALGAE`, `2` `CORAL STATION` chutes per alliance with aligned human racks, paying `REEF` `L1–L4` `maxPieces: 1`, `NET`, `PROCESSOR`, and `CAGE`s) and repairs `median-cycler` / `strong-cycler` reach in `kickoff/cast/`.
2. **Corridor graph ([`scripts/build_graph.py`](scripts/build_graph.py)):** compiles `kickoff/scenario/corridor-graph.json` (`105` nodes, `955` edges) and validates clearance for both `0.62 m` stowed and `1.40 m` extended envelopes.
3. **Concepts and behaviors ([`scripts/build_concepts.py`](scripts/build_concepts.py)):** writes candidate specs in `kickoff/concepts/` and policies in `kickoff/behaviors/`.
4. **Study specs ([`scripts/build_studies.py`](scripts/build_studies.py)):** generates all `9` SHA-256-pinned study specs in `kickoff/studies/` (`solo-scoring`, `reef-levels-coral-rp`, `algae-net-vs-processor`, `barge-climb-levels`, `coral-station-routes`, `ranking`, `break-even`, `partners`, `supply`).

## Regenerating project inputs and tables

Run with Python `>= 3.14` (and the `2025` game kernel installed in your Python environment):

```sh
bash scripts/build_showcase.sh
python scripts/study_table.py kickoff/results/ranking.json kickoff/results/solo-scoring.json
```
