# Strategy: 2025 REEFSCAPE (Championship rerun, kernel `41c9d3dc`)

Updated conceptual design strategy on `agent-frc v0.227.0` (`040e60c`) and kernel `41c9d3dc61ccfd21f84685fabb90ee97a23df37c`, keeping existing effective Preliminary Design (`Reef and Net 1.0`) intact.

## Rules and field basis

- Season pack `2025`, kernel `41c9d3dc61ccfd21f84685fabb90ee97a23df37c`.
- Native 2025 field and supplies ([`scenario/reefscape.json`](scenario/reefscape.json)): `6` `CORAL` and `6` `ALGAE` field marks, `12` `REEF` `ALGAE` (`1.05 m` and `1.35 m`), `2` `CORAL STATION` chutes per alliance (`29` drops every `2.1 s` with aligned off-field human racks), `1` `CORAL` preload per robot, paying `REEF` `L1–L4` (`branch` `maxPieces: 1`), `NET`, `PROCESSOR`, and `DEEP`/`SHALLOW` `CAGE`s.
- Pre-2025 historical calibration bands informed swerve speeds (`4.0–5.2 m/s`), transfer times (`0.12–0.65 s`), and fast winch `DEEP CAGE` climb durations (`1.8–2.2 s`) vs. a slower telescoping `SHALLOW CAGE` variant (`4.5 s`).

## Role discovery (CP3a, `6` seeds, `186` matches)

`meta:discover` over six alliances including counter-defense (`corridor_warden`, `pin_and_release`, `source_denier`) and `algae-net-specialist` ([`meta-matrix.md`](meta-matrix.md)):

| Rank | Alliance | W-L-T | Mean (±SE) | Worst | Nash % | Best Counter |
| ---: | --- | --- | ---: | ---: | ---: | --- |
| 1 | `split-lane-offense` | `30-0-0` | `+43.1±2.0` | `+11.1` | `100%` | `choke-control (+11.1)` |
| 2 | `choke-control` | `24-6-0` | `+29.1±1.1` | `−11.1` | `0%` | `split-lane-offense (−11.1)` |
| 3 | `pin-pressure` | `18-12-0` | `+11.8±1.4` | `−30.8` | `0%` | `choke-control (−30.8)` |
| 4 | `baseline-cyclers` | `12-18-0` | `−7.5±1.7` | `−40.3` | `0%` | `split-lane-offense (−40.3)` |
| 5 | `feeder-synergy` | `5-25-0` | `−33.6±2.7` | `−67.8` | `0%` | `split-lane-offense (−67.8)` |
| 6 | `station-denial` | `1-29-0` | `−43.0±1.8` | `−79.1` | `0%` | `split-lane-offense (−79.1)` |

`split-lane-offense` is the unique `100%` Nash meta-staple; `choke-control` (`corridor_warden`) replaces `pin-pressure` as its strongest empirical counter (`+11.1` margin).

## Selected role & architecture

**Primary role:** `reef-and-net-hybrid` ([`role-selection.json`](role-selection.json)), fallback `l4-coral-specialist` (`l4-express`).
**Selected CP4 concept:** **`reef-and-net-shallow`** ([`concept-selection.json`](concept-selection.json)) — empirical `#1` Pareto winner in both `physics3d --strict-qc` `solo-scoring` (`+163.67`, `6/6` `soloExpectation` PASS) and the 5-context, 6-seed `ranking` matrix (`+55.63±16.91`, worst `−6.00`, `3.933` RP, `0` violations, `fragile: false`).

Full details: [`conceptual-design.md`](conceptual-design.md) and [`docs/concept/index.html`](../docs/concept/index.html).
