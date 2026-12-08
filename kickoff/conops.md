# Concept of operations: 2025 alliance CORAL scorer

Status: **provisional**. The role was chosen by the agent from the Kickoff evidence below for the owner to confirm. Nothing here is selected; `concept:select` has not been run.

## Role

Score CORAL on the REEF every cycle of the match, from AUTO to the last seconds, and finish on a deep CAGE when the clock allows. Help partners by taking the levels they cannot reach (L4) and leaving the lower levels to them.

- **Scored events.** CORAL on L1–L4 (AUTO 3/4/6/7, TELEOP 2/3/4/5), LEAVE (3), deep CAGE (12) or PARK (2). The ALGAE NET (4) and PROCESSOR (6) are a secondary job for one candidate.
- **Ranking points in view.** AUTO RP (all robots LEAVE and at least 1 CORAL in AUTO), CORAL RP (5 CORAL on each of the levels, 3 levels with Coopertition), BARGE RP (14 BARGE points).
- **Reserve time.** About 10 s before the end for a deep CAGE climb (6–7 s climb plus approach). Rehearsal does not pay CAGE points in Agent FRC 0.169.0, so the climb is priced separately in the concept study.
- **Fallback.** If the CAGE climber fails, PARK in the BARGE ZONE and keep cycling until about 3 s remain.

## One CORAL, start to finish (blue, regional context)

| Step | Where | Time and energy | Shared resource |
| --- | --- | --- | --- |
| Approach | From the REEF face to a CORAL STATION drop, about 3.5 m | about 1.2 s at 4.4 m/s with 5 m/s² | Lane past the REEF shared with two partners |
| Capture | Funnel at the station drop | 1.0–1.4 s hand-off and settle | The HUMAN PLAYER feeds one CORAL every 2.5 s per station (native interval); in the studies the feed was not the limit |
| Retain and transfer | Funnel into the end effector | 0.1 s | — |
| Travel loaded | Station to the chosen REEF face | about 1.2 s | REEF faces shared; the AI avoids a face a partner holds |
| Place | Raise, align, place, stow | 2.2–3.6 s by candidate, **the same at every level in the model** | One branch per CORAL; L4 has 12 per alliance |
| Reset | Stow and turn for the station | included above | — |

Overlap: none in the model (`intakeWhileScoring: false`); the robot runs one leg at a time.

## Candidates

| Candidate | Allocation of functions | What it gives up |
| --- | --- | --- |
| [`l4-express`](concepts/l4-express.json) | Station funnel, two-stage elevator to L4, single CORAL end effector, deep CAGE hook | ALGAE entirely; floor pickup |
| [`all-rounder`](concepts/all-rounder.json) | Same CORAL path plus an ALGAE roller on the carriage that clears REEF ALGAE into the NET | Weight (48–52 kg, at the R103 limit) and slower CORAL placement |
| [`low-reef-sprinter`](concepts/low-reef-sprinter.json) | Station funnel, a short single-stage pivot for L1–L3, a lighter and faster chassis | L4 (the highest-value CORAL) |

Every number in the concept files is labelled `assumed`. The limits screen (`concept:check`, 2025 rules, event `event.other`) passes the perimeter and starting height for all three; it cannot yet decide mass (R103) or extension (R105) from design intent, so those stay open ([check results](../experiments/concept-study/check/)).

## Open questions carried forward

- Does L4 pay for its elevator stroke? The model charges no extra time for height, so the study states how much slower an L4 robot could be and still win, not how much slower it is.
- How much of the margin is the partners'? Answered by the partner study.
- Is the deep CAGE worth its reserve time? Priced outside the rehearsal from each candidate's scoring rate.
