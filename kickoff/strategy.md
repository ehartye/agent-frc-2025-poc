# 2025 Kickoff: role evidence and provisional role

**Status: provisional, for the owner to confirm.** The agent chose the role below from this evidence so conceptual design could proceed; no student or owner has accepted it.

## Rules basis

frc-design-kernel `8bd82df` (game model 33, answers 3), season 2025 REEFSCAPE (manual V0–V13, field drawings FE-2025 rev C), event `event.other` (regional or district), qualification match, base reading. Agent FRC 0.169.0 (`3040791`). Scenario: [`scenario/reefscape.json`](scenario/reefscape.json), built by [`scripts/build_scenario.py`](../scripts/build_scenario.py), whose project premises are listed in the file. All rehearsals ran through `scripts/run_kernel.sh` with the project's kernel intake shim ([why](../scripts/kernel_shim/sitecustomize.py)).

## Reference cast

The seeded cast from `kickoff:seed-cast` is kept in [`seeded-cast/`](seeded-cast/) as produced; it cannot play 2025 (its cyclers shoot CORAL, no bot handles ALGAE, its behaviors miss the area every native piece sits in). The project cast in [`cast/`](cast/) ([builder](../scripts/build_cast.py)) has a kit (L1–L3), a mid and a strong CORAL cycler and an ALGAE specialist, calibrated so that a mid robot places about 11 CORAL a match (a strong-regional level; see the builder's notes).

## Role discovery: meta matrix

`meta:discover` over four alliances, both sides, seed 1 ([matrix](meta/meta-matrix.md), [JSON](meta/meta-matrix.json)):

| Rank | Alliance | W-L-T | Mean margin | Worst | Nash weight |
| --- | --- | --- | --- | --- | --- |
| 1 | `regional-mix` (strong + mid + kit) | 3-0-0 | +51.0 | +32.5 | 100% |
| 2 | `three-coral` (3 mid CORAL cyclers) | 1-2-0 | −0.3 | −32.5 | 0% |
| 3 | `coral-plus-algae` (2 mid + ALGAE specialist) | 2-1-0 | −4.2 | −47.0 | 0% |
| 4 | `coral-plus-defense` (2 mid + corridor warden) | 0-3-0 | −46.5 | −73.5 | 0% |

What it says, within this model:

- **Scoring beats defence.** Trading a CORAL cycler for a corridor warden costs about 46 points a match; the model's defence does not slow two cyclers enough to repay a lost scorer.
- **A dedicated ALGAE robot adds nothing over a third CORAL robot** (−4.2 vs −0.3). With 9 ALGAE on the field per alliance (3 staged, 6 on the REEF, a project premise), an ALGAE role runs out of pieces.
- **One strong all-rounder carries an alliance** (+51). Its edge is cycle count: the alliance is limited by the CORAL STATION feed (one CORAL per 2.5 s per station, native) and by the 36 L2–L4 branches, which fill before the end.

## Provisional role

**Alliance CORAL scorer**: cycle CORAL from the stations every phase, take whatever reef level is open, and climb a deep CAGE at the end. Fallback: PARK and keep cycling. Overturned if: a defended or feed-starved context makes a single fast scorer lose to a scorer-plus-defender alliance, or a REEF ALGAE count that blocks branches (not modelled) makes clearing ALGAE a prerequisite for scoring L2–L3.

The [concept of operations](conops.md) and the [concept study](../experiments/concept-study/README.md) follow from this role.

## Limits

One seed; four alliances; no ranking points (the CAGE is not paid in rehearsal, so the BARGE RP cannot be judged); REEF ALGAE do not block branches in the model.
