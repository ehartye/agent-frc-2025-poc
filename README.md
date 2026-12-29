# REEFSCAPE 2025 robot project

A design-first FRC project for the `2025` game **REEFSCAPE**, locked through **`CP1–CP4`** on kernel `972af0a4a0eeb21f1cde0302032cf483f664017f`.

**Where it stands:** **Conceptual Design Showcase at `CP1 → CP2 → CP3a → CP3b → CP4` `approved` — the team selected `#1 reef-and-net` ([`kickoff/concept-selection.json`](kickoff/concept-selection.json), `8` accepted preliminary-design premises in `kickoff/premises/`, ready for `concept:promote` to Preliminary Design 1.0).** On kernel `972af0a4a0eeb21f1cde0302032cf483f664017f`, `reef-and-net` is the statistically separated `#1` in `ranking` (`+15.83` mean margin, `95% CI [+6.62, +25.05]`, `4.06` mean RP, `0` violations) and passes `solo-scoring` `12/12` in 3D MuJoCo (`+158.00` mean margin, `soloExpectation.allPassed: true`). All five candidates (`reef-and-net`, `l4-express`, `low-reef-sprinter`, `reef-and-net-shallow`, and `median-reference` / `median-cycler`) pass `concept:check` (`5/5` `valid: true, feasible: true` at kernel `972af0a4a0eeb21f1cde0302032cf483f664017f`) and are published across `9` studies, `40` packed runs in `docs/concept/replays/manifest.json` (`18` 3D MuJoCo + `17` `cp1-*` rough cuts + `5` `cp2-combo-*` routine combinations), and the featured CP3a championship replay (`docs/concept/cp3a-replays/`).

- [Kickoff storyboard: CP1 motion scope (`17` catalog motions: `8` analyze, `8` defer, `1` exclude)](kickoff/motion-scope.json)
- [CP2 motion narratives (`8` verified circuit sweeps + `5` routine combinations) & approved archetypes (`5` cards)](kickoff/archetype-approval.json)
- [CP3a meta discovery matrix (`4` alliances × `2` seeds, `28` matches)](kickoff/meta-matrix.md) & [role selection (`reef-and-net-hybrid`, fallback `l4-coral-specialist`)](kickoff/role-selection.json)
- [CP3b candidate pool (`5/5` valid & feasible)](kickoff/candidate-pool.json)
- [CP4 concept selection (`reef-and-net` selected for Preliminary Design, `8` premises)](kickoff/concept-selection.json)
- [Strategy brief](kickoff/strategy.md)
- [Concept of operations](kickoff/conops.md)
- [Conceptual design: candidate pool, 3D opportunity studies, ranking & sweeps](kickoff/conceptual-design.md)
- [Solo 3D expected-vs-actual audit (`soloExpectation.allPassed: true`)](kickoff/solo-evaluation.md)
- [Interactive Conceptual Design Showcase](docs/concept/index.html) ([published site](https://ehartye.github.io/agent-frc-2025-poc/))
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
