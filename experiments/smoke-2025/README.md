# Smoke test: can Agent FRC 0.169.0 score a 2025 match?

**Question.** The earlier reboot paused because coral placement, 2025 openings and L4 supports were missing. Does Agent FRC 0.169.0 (`3040791`) with frc-design-kernel `8bd82df` (game model 33, answers 3) now pay REEFSCAPE scoring natively?

**Inputs.** `kickoff/scenario/reefscape.json` built by `scripts/build_scenario.py` from the native 2025 field; all six robots swapped to one bot and one behavior per run. Kinematic mode, event `event.other`, qualification, seed 1. Runs dated 2026-12-07.

| Run | Bot / behavior | Length | Blue / Red | Native credits | Solver time |
| --- | --- | --- | --- | --- | --- |
| 1 | seeded `median-cycler` / seeded `independent-cycler` | 153 s | 0 / 0 | none | 197 s |
| 2 | seeded `kit-workhorse` / seeded `independent-cycler` | 153 s | 30 / 30 | 3 L4 + 3 LEAVE per alliance (auto preloads only) | 182 s |
| 3 | seeded `kit-workhorse` / `kickoff/behaviors/reef-cycler.json` | 153 s | 160 / 195 | L1 13, L2 21, L3 24, L4 24, LEAVE 6 | 143 s |
| 4 | `probe.json` (coral + algae + net + processor + climber) / `probe-behavior.json` | 153 s | 241 / 241 | L1 54, L2 24, L3 24, L4 24, NET 6, LEAVE 6, PARK 1 | 177 s |
| 5 | `probe-processor.json` (no net output) / `probe-behavior.json` | 60 s | 172 / 179 | L2 15, L3 24, L4 24, PROCESSOR 5, LEAVE 6 | 72 s |

Credit counts are both alliances together. Score reports were `complete` with no penalties.

## What it shows

- **Paid natively:** CORAL placed on L1 (trough), L2, L3 and L4 branch copies; ALGAE through the PROCESSOR opening; ALGAE placed on the NET; LEAVE; PARK.
- **Not paid:** CAGE points. Robots latch (runs 4: 5 of 6 latched at 141.7–146 s), but the engine keeps the latched robot at floor height and never asserts the CAGE setting (`ach.cage-deep` / `ach.cage-shallow`, judged by officials at 0 s), so `ach.on-deep-cage` cannot hold. The engine also completes any climb after `min(2.0, climbTime)` seconds.
- **Run 1:** the seeded median cycler scores CORAL with a `ranged` output, so no 2025 target accepts it and every robot holds its preload all match (`no_eligible_behavior`).
- **Run 2:** the seeded behaviors' stock areas omit `zone.alliance-side-beyond-barge`, where every native 2025 stock and staffed piece sits, so no robot collects after its preload.
- **Run 3 before the staffed-supply premise:** the native staffed CORAL drop (7.417, ±3.149) lies inside the CORAL STATION keepout, and the default rehearsal bounds (±8.0 × ±3.8 m) are smaller than the 2025 field (±8.77 × ±4.03 m); two robots wedged for the rest of the match (the first inside the keepout; that the bounds caused the second is unsettled). The scenario now feeds both CORAL STATIONS from just outside the keepout.

## Limits

The kinematic model is optimistic: a probe with a 0.45 s placement and 3.6 m/s drive cycles a CORAL in under 2 s, so for so fast a probe the CORAL STATION feed interval (2.5 s, native) can become the binding rate. Placement time does not depend on target height. Treat every rate in a concept as a premise.

These runs predate the project's kernel intake shim and the connected corridor graph, so their scores are not comparable with the concept study; they answer only "is it paid". Their summaries and native per-alliance credits are kept in [`../run-extracts.json`](../run-extracts.json) (`smoke-2025/*`). To rerun one: `scripts/run_kernel.sh <plugin>/scripts/concept-rehearsal.mjs match --scenario kickoff/scenario/reefscape.json --mode kinematic --swap-bot "*=<bot>" --swap-behavior "*=<behavior>" --json-out artifacts/<name>.json` (the wrapper now also loads the shim).
