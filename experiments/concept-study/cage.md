# Pricing the deep CAGE climb outside the rehearsal

**Why this is a project calculation.** Agent FRC 0.169.0 rehearsal never pays CAGE points: the engine does not assert the CAGE setting and keeps a latched robot on the carpet, and it ends every climb after at most 2 s. So the deep CAGE (12 points, and most of the 14-point BARGE RP) cannot be part of the native margin. This note prices it from each candidate's native scoring rate instead. It is labelled **non-native**.

**Inputs.** One kinematic match per candidate in B1 of `kickoff/scenario/reefscape.json` (seed 1, mid partners and opponents, kernel `8bd82df` + intake shim), run 2026-12-08:

| Candidate | Focal placements in 153 s | Focal rate (pieces/s) | Points per piece (assumed 3.5, a TELEOP L2–L4 mix) | Scoring rate (points/s) |
| --- | --- | --- | --- | --- |
| `l4-express` | 16 CORAL | 0.105 | 3.5 | 0.37 |
| `all-rounder` | 15 (CORAL and ALGAE) | 0.098 | 3.5 | 0.34 |
| `low-reef-sprinter` | 22 CORAL | 0.144 | 3.5 | 0.50 |

In every match the blue L3 and L4 branches were full before the end (12 each); L2 filled only beside the sprinter (blue L2: 10, 2 and 12 of 12 for the three candidates). The last cycles therefore score L2 (3) or L1 (2), below the 3.5 average, so the rates above overstate what the last 20 s are worth and the break-even climb times are, if anything, longer.

## Break-even climb time

The climb displaces the cycles the robot would have run meanwhile. With an approach of about 1.5 s from the REEF to the BARGE, the deep CAGE pays while

`climbTime + 1.5 s < 12 points / scoring rate`

| Candidate | Break-even climb time | Concept `climbTime` | Margin |
| --- | --- | --- | --- |
| `l4-express` | 31 s | 6 s | 25 s |
| `all-rounder` | 34 s | 7 s | 27 s |
| `low-reef-sprinter` | 22 s | 5 s | 17 s |

**Finding.** The deep CAGE is worth attempting for every candidate unless the climb takes longer than about 20–30 s, far above the 5–7 s assumed. It does not change the ranking; the question it leaves for preliminary design is whether each concept can carry a climber within its mass budget (the `all-rounder` is already at 48–52 kg of the 52.16 kg R103 limit).

**Limits.** One seed per candidate; the 3.5 points per piece is assumed; the BARGE RP and the late-match reef saturation are not modelled. A native CAGE result needs a kernel fix ([wiki item `frc-design-kernel-concept-2025-cage-unpaid`]).
