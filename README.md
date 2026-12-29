# REEFSCAPE 2025 robot project

A design-first FRC project for the `2025` game **REEFSCAPE**, refreshed with the `CP1–CP3b` Kickoff storyboard on kernel `18d1e92a9a3e8de2bd193a49623382cdd374efeb`.

**Where it stands:** **Kickoff & Concept Workbench at `CP1 → CP2 → CP3a → CP3b` `approved` (`CP4` next up / in review) — `#1 reef-and-net` leads `ranking` (`+20.83` mean margin, `4.00` RP) and passes `solo-scoring` `12/12` in 3D MuJoCo (`soloExpectation.allPassed: true`).** Three primary candidates (`reef-and-net`, `l4-express`, `low-reef-sprinter`), the `reef-and-net-shallow` endgame variant, and `median-reference` (`median-cycler`) pass `concept:check` (`5/5` `valid: true, feasible: true` at kernel `18d1e92a9a3e8de2bd193a49623382cdd374efeb`) and are published across `9` studies, `40` packed runs in `docs/concept/replays/manifest.json` (`18` 3D MuJoCo + `17` `cp1-*` rough cuts + `5` `cp2-combo-*` routine combinations), and the featured CP3a championship replay (`docs/concept/cp3a-replays/`).

- [Kickoff storyboard: CP1 motion scope (`17` catalog motions: `8` analyze, `8` defer, `1` exclude)](kickoff/motion-scope.json)
- [CP2 motion narratives (`8` verified circuit sweeps + `5` routine combinations) & approved archetypes (`5` cards)](kickoff/archetype-approval.json)
- [CP3a meta discovery matrix (`4` alliances × `2` seeds, `28` matches)](kickoff/meta-matrix.md) & [role selection (`reef-and-net-hybrid`, fallback `l4-coral-specialist`)](kickoff/role-selection.json)
- [CP3b candidate pool (`5/5` valid & feasible)](kickoff/candidate-pool.json)
- [Strategy brief](kickoff/strategy.md)
- [Concept of operations](kickoff/conops.md)
- [Conceptual design: candidate pool, 3D opportunity studies, ranking & sweeps](kickoff/conceptual-design.md)
- [Solo 3D expected-vs-actual audit (`soloExpectation.allPassed: true`)](kickoff/solo-evaluation.md)
- [Interactive Kickoff & Concept Workbench](docs/concept/index.html) ([published site](https://ehartye.github.io/agent-frc-2025-poc/))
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
