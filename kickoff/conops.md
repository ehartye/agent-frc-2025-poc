# Concept of operations: 2025 REEFSCAPE

Provisional, for the role in [strategy.md](strategy.md). The owner has not chosen a role or a concept.

## Mission

Score CORAL on our REEF from the CORAL STATIONS for the whole match, take REEF ALGAE when it pays, and finish on a DEEP CAGE. The robot must still be useful when its partners are weak (kit robots with rookie drivers) or strong enough to fill the REEF themselves.

## Match timeline

| Period | What the robot does | Evidence |
| --- | --- | --- |
| AUTO (15 s) | Leave the starting line and place the preloaded CORAL on L4 (L3 for the sprinter). | Every match in the rerun pays `ach.leave` and `ach.coral-scored-in-auto` for the preload. |
| TELEOP | Cycle a CORAL STATION drop to the nearest open REEF face, highest open BRANCH first. The reef-and-net candidate also pulls REEF ALGAE (1.05 m and 1.35 m) and places it in the NET from its side of the BARGE. | Native supply (rechecked on `bd608d1`): per alliance, 2 stations × 29 CORAL every 2.5 s. Across the field, 6 CORAL and 6 ALGAE on the marks and 12 REEF ALGAE. |
| Endgame (last ~16 s) | Drive to a free CAGE on our side of the BARGE and climb to a DEEP CAGE. | `ach.on-deep-cage` paid in the rerun's matches, latched at 144–149 s in the seeded match. |

## Operating conditions

- Field: the native 2025 field and stock (`kickoff/scenario/reefscape.json`), regional qualification.
- Partners: from two rookie kit workhorses up to two elite strong cyclers. With median or better partners the REEF fills and CORAL runs out (supply-bound), so extra CORAL speed buys little there.
- Opponents: three median cyclers in every study.

## Candidates

| Candidate | Concept | What it bets on |
| --- | --- | --- |
| L4 Express | [l4-express.json](concepts/l4-express.json) | Highest-value CORAL (L4) with a fast two-stage elevator (L4 at 1.83 m). |
| Reef and Net | [reef-and-net.json](concepts/reef-and-net.json) | CORAL on every level plus ALGAE in the NET, a second scoring stream when CORAL runs short. |
| Low Reef Sprinter | [low-reef-sprinter.json](concepts/low-reef-sprinter.json) | A short, light, fast robot on L1–L3 only. |

All three start from the project cast's median cycler (the seeded one with its CORAL reach repaired), so their differences are role differences, not calibration differences. Every value is labelled `assumed` with its basis, and each passes `concept-check` against the 2025 robot rules ([experiments/concept-check](../experiments/concept-check/l4-express.json)).

## What would overturn this

- A partner population that leaves CORAL on the field (slower human players, slower partners) favours pure CORAL speed; [study C](../experiments/concept-study/study-c-supply.json) sweeps the CORAL STATION interval.
- If ALGAE handling were far slower than assumed, the NET stream would lose its value; [study A](../experiments/concept-study/study-a-break-even.json) sweeps it from 0.6 to 10 s a piece.
