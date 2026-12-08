# 2025 concept study: three CORAL-scorer candidates

**Question.** For the provisional alliance CORAL-scorer role ([strategy](../../kickoff/strategy.md), [ConOps](../../kickoff/conops.md)), which allocation of functions earns the most paid match points, where does each stop being competitive, and how much does it depend on its partners?

**Not a decision.** The ranking is a recommendation from the modelled field. `concept:select` has not been run; the pick is the team's.

## Basis

- Agent FRC 0.169.0 (`3040791`), frc-design-kernel `8bd82df` (game model 33, answers 3), season 2025, event `event.other`, qualification, base reading.
- Scenario [`kickoff/scenario/reefscape.json`](../../kickoff/scenario/reefscape.json): the native 2025 field, stock and preloads, with project premises for both CORAL STATION feeds and the REEF ALGAE (see the builder).
- **Every match ran with the project's kernel intake shim** ([`scripts/kernel_shim`](../../scripts/kernel_shim/sitecustomize.py)): without it CORAL-only robots pick up ALGAE and stop for the match. Results are "kernel `8bd82df` + intake shim".
- Studies ran through [`scripts/run_study.mjs`](../../scripts/run_study.mjs), which calls the plugin's own `runTournament` with a longer time budget: the 0.169.0 CLI stops any 2025 study at 900 s.
- Kinematic mode. B1 is the focal slot; opponents are three mid CORAL cyclers throughout.

## The candidates

| Candidate | What it does | Mass budget | Limits screen |
| --- | --- | --- | --- |
| [`l4-express`](../../kickoff/concepts/l4-express.json) | Station CORAL to L1–L4, 3.0 s placement, deep CAGE | 45–50 kg | perimeter and starting height PASS; R103/R105 open ([check](check/l4-express.json)) |
| [`all-rounder`](../../kickoff/concepts/all-rounder.json) | CORAL L1–L4 (3.6 s) plus REEF ALGAE into the NET (2.0 s) | 48–52 kg | same ([check](check/all-rounder.json)) |
| [`low-reef-sprinter`](../../kickoff/concepts/low-reef-sprinter.json) | Station CORAL to L1–L3 only, 2.2 s placement, faster chassis | 38–44 kg | same ([check](check/low-reef-sprinter.json)) |

## A. Ranking and break-even points

[Study](study-a-break-even.json) · [results](results-a-break-even.json) · [page](results-a-break-even.html). Mid partners, 4 seeds, 72 matches, 50 min on 8 workers; refined by study D.

| Rank | Candidate | Mean margin | 95% interval | Pareto |
| --- | --- | --- | --- | --- |
| 1 | `low-reef-sprinter` | +32.3 | 25.6 to 38.9 | yes |
| 2 | `all-rounder` | +27.5 | 21.2 to 33.8 | no |
| 3 | `l4-express` | +12.8 | 5.8 to 19.7 | no |

**The ranking is fragile, and ranks 1 and 2 overlap.** The sprinter's and all-rounder's 95% intervals overlap at 4 seeds. Three one-at-a-time variants hand the lead to the `all-rounder`: its own CORAL placement at 2.4 s (instead of 3.6), or the sprinter's at 3.4 s or 4.6 s.

**How to read a break-even.** The study reports the first swept value at which a candidate stops being competitive, so the true crossing lies between that value and the last competitive one. Study D ([study](study-d-break-even-fine.json) · [results](results-d-break-even-fine.json), 28 matches) swept finer around the two crossings that matter.

| Candidate and quantity | Base | Competitive range | Break-even (95% interval) | Reading |
| --- | --- | --- | --- | --- |
| sprinter, CORAL placement time | 2.2 s | 1.2–2.6 s | **between 2.6 and 3.0 s, interpolated about 2.65 s** (study D; study A's coarse grid said 3.4) | Stays first only while its placement is under about 2.65 s: a margin of about 0.45 s |
| sprinter, top speed | 4.8 m/s | 3.6–5.6 m/s, all | none | Flat. The plugin's own reading of a flat speed sweep is that short routes never reach top speed; acceleration was not swept |
| all-rounder, CORAL placement time | 3.6 s | not competitive at base | overtakes **between 2.4 and 2.8 s** (study A +35.5 at 2.4 s; study D +23.5 at 2.8, +28.8 at 3.2, all below +32.3) | Needs a CORAL placement about 1 s faster to lead; study D's values are not monotonic, so seed noise (SE about 3.4) is as large as the steps |
| all-rounder, NET time | 2.0 s | not competitive | none in 1.0–4.0 s | ALGAE speed is not what holds it back |
| l4-express, CORAL placement time | 3.0 s | not competitive | none in 2.0–6.0 s (best +26 at 2.0 s) | Never leads in this context |
| l4-express, intake time | 1.2 s | not competitive | none in 0.8–2.4 s | Flat |

**Why, from the native logs** ([run extracts](../run-extracts.json), one seed each). The 24 L3 and L4 branches fill in every match whoever is in B1, because the partners (and the AI's priorities) go there first. The CORAL STATION feed is not the limit: blue used 36–42 of about 63 CORAL available. What differs is how many CORAL the focal robot places: the sprinter 22, the `l4-express` 16, the `all-rounder` 15 plus 8 ALGAE in the NET by its alliance. The sprinter's extra cycles fill L2 (12 of 12, against 10 and 2) and start on L1. The model charges no extra time to reach L4, so the `l4-express` is if anything favoured, and still trails: its L4 reach adds little when partners fill L4 anyway.

## B. Performance across alliance partners

[Study](study-b-partners.json) · [results](results-b-partners.json) · [page](results-b-partners.html). Six partner sets in B2–B3 ([`kickoff/cast/partners`](../../kickoff/cast/partners)), opponents fixed, 3 seeds, the cast's mid robot as the yardstick, 72 matches, 41 min.

Mean margin (lift over the mid reference in the same partners, ± paired SE):

| Partners | `l4-express` | `all-rounder` | `low-reef-sprinter` | mid reference |
| --- | --- | --- | --- | --- |
| weak (two kit bots, rookies) | +0.7 (+18 ± 11) | **+8.7 (+26 ± 3)** | −17.3 (0 ± 6) | −17.3 |
| mid (two mid CORAL cyclers) | +10.3 (+9 ± 5) | +27.0 (+26 ± 5) | **+33.7 (+33 ± 4)** | +1.0 |
| strong (two elite all-rounders) | +85.0 (+14 ± 11) | +79.0 (+8 ± 2) | **+98.3 (+28 ± 4)** | +70.7 |
| mixed (one strong, one kit) | +57.3 (+21 ± 21) | +56.3 (+20 ± 19) | **+69.3 (+33 ± 18)** | +36.7 |
| ALGAE partner (mid + ALGAE specialist) | +29.0 (+19 ± 2) | −12.0 (−22 ± 20) | **+48.3 (+38 ± 4)** | +10.3 |
| same role (two copies of itself) | +44.0 (+43 ± 4) | **+53.7 (+53 ± 7)** | +33.3 (+32 ± 2) | +1.0 |
| **mean lift / spread / signal-to-noise** | +20.7 / 33.7 / 0.97 | +18.4 / 75 / 1.91 | **+27.2** / 38 / 1.51 | — |
| worst partner set | mid (+10.3) | ALGAE partner (−12.0) | weak (−17.3) | weak |

**What it shows.**

- **`low-reef-sprinter`** leads with mid, strong, mixed and ALGAE partners, but **with two kit partners it is no better than a mid robot** (lift 0): kit bots cannot reach L4 either, so nobody on the alliance scores L4. It needs one partner with L4.
- **`all-rounder`** is the best partner for a weak alliance (+26 over the reference) and the best "three of us" robot, but it **collides with an ALGAE specialist** (−22 ± 20: two robots chasing 9 ALGAE; noisy, but it is the only negative lift). It is the most partner-sensitive (spread 75, signal-to-noise 1.9, so the spread is real).
- **`l4-express`** is the steadiest (spread 34, signal-to-noise about 1: its differences across partners are within seed noise). It is never first, and it is last of the three with mid partners. Its lowest lift is with mid partners (+9); its lowest margin is with weak partners (+0.7).

## C. Station feed stand-in

[Study](study-c-intake-ceiling.json) · [results](results-c-intake-ceiling.json) · [page](results-c-intake-ceiling.html). A match-wide intake ceiling for every robot (2.0, 0.5, 0.25 pieces/s) stands in for a slower CORAL STATION hand-off; the feed interval itself cannot be swept in 0.169.0. Mid partners, 4 seeds, 36 matches, 12 min. The base values reproduce study A exactly.

| Intake ceiling | `l4-express` | `all-rounder` | `low-reef-sprinter` |
| --- | --- | --- | --- |
| 2.0 pieces/s (not binding) | +12.8 | +27.5 | **+32.3** |
| 0.5 pieces/s | +17.3 | +9.8 | **+25.8** |
| 0.25 pieces/s | *+17.8* | *−10.5* | *+15.3* |

The sprinter stays first down to 0.5 pieces/s. **The 0.25 row is not valid:** at that ceiling every intake takes 4.0 s, equal to the behaviors' `confirm_s`, and a check match logged 3–15 confirm timeouts per robot ([run extracts](../run-extracts.json), `check-intake-ceiling-0.25-l4-express`). Its apparent flip to the `l4-express` is that artifact, not scarcity. The `all-rounder` falls furthest at 0.5 because its ALGAE intake is throttled too.

## Endgame

The deep CAGE is not paid in rehearsal. Priced from each candidate's own scoring rate ([cage.md](cage.md), non-native): it pays for every candidate unless the climb takes more than about 20–30 s, against 5–7 s assumed. It does not change the order.

## Three candidates for the team

1. **`low-reef-sprinter`**: first in most contexts and the lightest (38–44 kg), but its lead over the `all-rounder` is within the intervals, it holds only while its placement stays under about 2.65 s, and it is no better than a mid robot when no partner can score L4. Measure first: real L1–L3 placement time.
2. **`all-rounder`**: a close second, the best with weak partners and as three of a kind, and would lead with a CORAL placement about 1 s faster (2.4–2.8 s). Heaviest (up to the R103 limit) and a poor match for an ALGAE-specialist partner. Measure first: CORAL placement time with an ALGAE roller on the carriage, and mass.
3. **`l4-express`**: third with mid partners and never first, but the most partner-independent and the one that keeps L4 at full speed with weak partners. It would rise if L4 were less contested or if placement height cost time (which the model cannot show).

## Limits of this evidence

- Kinematic model: no alignment, defence contact or driver error beyond the reference times; placement time does not depend on height; REEF ALGAE do not block branches.
- CAGE points are not paid; the BARGE and CORAL ranking points are not compared.
- A project intake shim and project scenario premises (both CORAL STATION feeds, REEF ALGAE) are part of every result.
- One context for the break-even study; 3–4 seeds per cell; the reference cast is calibrated to a strong-regional level.
- Defence was not tested: the scenario's corridor graph has no choke points, so a corridor warden affects nobody.
- Tier-2 (`physics3d`) rehearsal was tried and does not complete a 2025 CORAL placement (20 s check, [run extracts](../run-extracts.json)), so no result here is confirmed in 3D.
