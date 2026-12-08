# Strategy: 2025 REEFSCAPE (provisional)

The owner has not chosen a role. This page records what rerun 4's evidence says (Agent FRC 0.176.0); it reproduces rerun 3 match for match.

## Rules and field basis

- Agent FRC 0.176.0 (`9e69506`), frc-design-kernel `bd608d1` (model 33, answers 3), installed season pack 2025.
- Field, supplies and endgame are native (rechecked on `bd608d1`). The field holds 6 CORAL and 6 ALGAE on the marks and 12 REEF ALGAE (1.05 m and 1.35 m). Each alliance has two CORAL STATIONS of 29 drops every 2.5 s, and each robot a CORAL preload. LEAVE, CORAL L1–L4, the NET and DEEP CAGES are paid by the referee.
- The seeded starter scenario (`kickoff/seeded-cast/scenario.json`) plays, but it lists every elevated solid as a place target (CAGES, ANCHORS, CORAL marks, the REEF base). Its median cycler cannot reach the L4 targets, and its strong cycler cannot reach the NET. The project scenario [reefscape.json](scenario/reefscape.json) keeps only the paying targets ([build_scenario.py](../scripts/build_scenario.py)). It adds a 42-node corridor graph ([build_graph.py](../scripts/build_graph.py)) and uses a cast with those two reaches repaired (`kickoff/cast/`).

## Role discovery

`meta:discover` over the five seeded alliances on the project cast ([meta-discover.md](../experiments/meta/meta-discover.md), 2 seeds, 50 matches):

| Alliance | Mean margin | Nash weight | Reading |
| --- | --- | --- | --- |
| baseline-cyclers | +21.5 | 50 % | Three independent scorers |
| split-lane-offense | +21.5 | 50 % | Same as the baseline. Its lanes weight `zone.above-net blue 1` and `zone.reef-zone red 1` at 3.0, which give a CORAL-only robot nothing to collect |
| feeder-synergy | +13.2 | 0 % | The feeder only cycles (2025 has no ferry target, which the tool now warns about) |
| choke-control | −24.5 | 0 % | A corridor warden gives up a scorer's points |
| pin-pressure | −31.8 | 0 % | A pin defender costs more than it denies |

Defense is dominated, and the model offers no working cooperative role on 2025. Independent scoring is the only role with weight.

## Provisional role

**An independent REEF scorer that climbs to a DEEP CAGE.** With median partners, an alliance fills all 36 L2–L4 BRANCHES and runs through its CORAL supply. The concept study measures each candidate with weak partners as well as mid ones. In it, the ALGAE candidate's edge shows with mid partners, where CORAL runs short, not with weak ones. A second scoring stream (ALGAE into the NET) is the main open question.

Concept of operations: [conops.md](conops.md). Candidates and evidence: [experiments/concept-study/README.md](../experiments/concept-study/README.md).
