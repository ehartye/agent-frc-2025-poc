# Strategy: 2025 REEFSCAPE (provisional)

The owner has not chosen a role. This page records what the rerun's evidence says so far.

## Rules and field basis

- Agent FRC 0.174.0 (`256b127`), frc-design-kernel `bb374cc` (model 33), installed season pack 2025.
- Field and supplies are native: 6 CORAL and 6 ALGAE on the marks, 12 REEF ALGAE (1.05 m and 1.35 m), two CORAL STATIONS of 29 drops every 2.5 s, one CORAL preload per robot. CAGES pay natively (`ach.on-deep-cage`).
- The seeded starter scenario cannot score beyond preloads, so the project scenario [reefscape.json](scenario/reefscape.json) adds REEF, NET and PROCESSOR targets from native geometry, using [extend_scenario.py](../scripts/extend_scenario.py).

## Role discovery

`meta:discover` over the five seeded alliances, repaired to play 2025 ([meta-discover.md](../experiments/meta/meta-discover.md), one seed, 25 matches, run twice with the same result):

| Alliance | Mean margin | Nash weight | Reading |
| --- | --- | --- | --- |
| baseline-cyclers | +17.0 | 33 % | Three independent scorers |
| feeder-synergy | +17.0 | 33 % | Same matches as the baseline: 2025 has no ferry target, so the feeder only cycles |
| split-lane-offense | +17.0 | 33 % | Same as the baseline. Its lane cyclers weight `zone.alliance-area` or `zone.bumper-zone`, which hold no 2025 stock, so they collect the same pieces. The rerun kept each lane's own area weights. |
| choke-control | −20.8 | 0 % | A corridor warden gives up a scorer's points |
| pin-pressure | −30.2 | 0 % | A pin defender costs more than it denies |

Defense is dominated, and no cooperative role (feeder, lanes) is available on the 2025 field in this model. Independent scoring is the only role with weight.

## Provisional role

**An independent REEF scorer that climbs to a DEEP CAGE**, judged by how much it adds to a weak or mixed alliance. With median or better partners the alliance fills all 36 L2–L4 BRANCHES and uses up its CORAL (supply-bound), so the robot's value shows where partners leave points on the field. A second scoring stream (ALGAE in the NET) is the main open question for the concept study.

Concept of operations: [conops.md](conops.md). Candidates and evidence: [experiments/concept-study/README.md](../experiments/concept-study/README.md).

## What would change the role

- A rules model with a ferry or hand-off target would let the feeder role be tested; today it cannot be.
- One seed per pairing: the three scoring alliances tie exactly, so the matrix does not separate them.
