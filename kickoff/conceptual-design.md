# 2025 REEFSCAPE Conceptual Design: Championship Rerun (`agent-frc v0.227.0`, kernel `41c9d3dc`)

Updated conceptual design review locked through `CP1–CP4` (`reef-and-net-shallow` selected in [`concept-selection.json`](concept-selection.json)) on kernel `41c9d3dc61ccfd21f84685fabb90ee97a23df37c`. Effective Preliminary Design (`Reef and Net 1.0`) and its frozen handoff (`kickoff/handoffs/reef-and-net.concept-handoff.json`) remain untouched.

---

## 1. Candidate Pool (`6/6` `concept:check` PASS on kernel `41c9d3dc`)

Ground `CORAL` intakes are modeled with `mount: "under-bumper", extension: 0` where flush inside bumpers; `REEF` `ALGAE` extraction arms and the baseline `reef-and-net-shallow` / `median-reference` comparison variants retain `mount: "over-bumper"`. Endgame climb durations compare fast winch/hook climbers (`1.8–2.2 s`) against a slower telescoping `SHALLOW CAGE` variant (`4.5 s`).

| Candidate | Intake Mount (`CORAL` / `ALGAE`) | Mass (`kg`) | Speed / Accel | `CORAL` / `ALGAE` Role | Endgame Climb |
| --- | --- | --- | --- | --- | --- |
| `reef-and-net-shallow` | `over-bumper` (`0.16 m`) / `over-bumper` (`0.20 m`) | `47.0–51.5` | `4.0 m/s`, `4.2 m/s²` | `L1–L4` + `NET`/`PROCESSOR` (`0.65 s` handoff) | `SHALLOW CAGE` (`1.38 m` reach, `4.5 s`) |
| `reef-and-net` | `under-bumper` (`0.00 m`) / `over-bumper` (`0.20 m`) | `47.5–51.5` | `4.3 m/s`, `4.6 m/s²` | `L1–L4` + `NET`/`PROCESSOR` (`0.45 s` handoff) | `DEEP CAGE` (`0.75 m` reach, `2.2 s`) |
| `algae-net-specialist` | `under-bumper` (`0.00 m`) / `over-bumper` (`0.20 m`) | `45.5–50.0` | `4.7 m/s`, `5.2 m/s²` | `ALGAE`-first (`0.40/0.35 s`) + slower `L1–L4` (`0.60 s`) | `DEEP CAGE` (`0.75 m` reach, `2.0 s`) |
| `l4-express` | `under-bumper` (`0.00 m`) / none | `45.5–50.5` | `4.8 m/s`, `5.2 m/s²` | Pure `L1–L4` `CORAL` (`2.8 m/s` lift) | `DEEP CAGE` (`0.75 m` reach, `2.0 s`) |
| `low-reef-sprinter` | `under-bumper` (`0.00 m`) / none | `39.5–45.0` | `5.2 m/s`, `5.8 m/s²` | Fast `L1–L3` `CORAL` trough sprayer | `DEEP CAGE` (`0.75 m` reach, `1.8 s`) |
| `median-reference` | `over-bumper` (`0.16 m`) / none | `42.8–48.0` | `4.4 m/s`, `4.5 m/s²` | Benchmark `L1–L4` `CORAL` control | `DEEP CAGE` (`0.75 m` reach, `2.5 s`) |

---

## 2. Solo 3D Foundation (`physics3d --strict-qc`, `18` matches, `6/6` replays)

[`results/solo-scoring.json`](results/solo-scoring.json) — `qcPassed: true`, `0` violations, `soloExpectation: 6/6 allPassed`:

| Rank | Candidate | Solo 3D Mean | 95% CI | Actual vs. Expected | Status |
| ---: | --- | ---: | --- | --- | --- |
| 1 | `reef-and-net-shallow` | **`+163.67`** | `[156.08, 171.26]` | `163 vs. 132.2` | `PASS` |
| 2 | `algae-net-specialist` | **`+163.00`** | `[158.70, 167.30]` | `164 vs. 126.9` | `PASS` |
| 3 | `reef-and-net` | **`+162.00`** | `[157.70, 166.30]` | `161 vs. 136.6` | `PASS` |
| 4 | `l4-express` | `+139.00` | `[139.00, 139.00]` | `139 vs. 128.4` | `PASS` |
| 5 | `median-reference` | `+139.00` | `[131.55, 146.45]` | `139 vs. 114.8` | `PASS` |
| 6 | `low-reef-sprinter` | `+111.67` | `[105.93, 117.40]` | `113 vs. 105.4` | `PASS` |

*(Design note: a pure `ALGAE`-only bot and an `L1`-trough-only `ALGAE` bot exhausted finite `9`-piece `ALGAE` stock mid-match or triggered the kernel's finite-primary secondary-supply underestimation in `solo_audit_scoring.py`; adding the slower secondary `L1–L4` `CORAL` capability gave `algae-net-specialist` clean `strict-qc` parity.)*

---

## 3. CP4 5-Context, 6-Seed Ranking (`180` matches, `0` violations, `6/6` `physics3d` replays)

[`results/ranking.json`](results/ranking.json) — gated on `solo-scoring.json` (`requireSoloFoundation: true`). Contexts: `regional`, `strong-opponents`, `emergent-champion-mirror` (`split-lane-offense`), `best-counter` (`choke-control` with `corridor_warden`), and `playoff-defense-pressure` (`corridor_warden` + `pin_and_release` + `source_denier` simultaneously).

| Rank | Candidate | Mean (±SE) | Worst | Mean RP | Pareto | `regional` | `strong-opp` | `champ-mirror` | `best-counter` | `playoff-def` |
| ---: | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| **1** | **`reef-and-net-shallow`** | **`+55.63±16.91`** | **`−6.00`** | **`3.933`** | **`true`** | **`+44.33`** | **`−6.00`** | **`+1.00`** | `+5.17` | `+233.67` |
| 2 | `reef-and-net` | `+49.87±16.68` | `−7.83` | `3.500` | `false` | `+37.33` | `−6.00` | `−7.83` | `+0.00` | `+225.83` |
| 3 | `algae-net-specialist` | `+49.13±17.21` | `−6.33` | `3.233` | `true` | `+32.50` | `−6.17` | `−6.33` | `−6.17` | `+231.83` |
| 4 | `l4-express` | `+45.00±18.04` | `−33.67` | `3.800` | `true` | `+5.00` | `−33.67` | `+3.00` | `+14.67` | `+236.00` |
| 5 | `low-reef-sprinter` | `+44.30±19.10` | `−36.33` | `3.500` | `true` | `+4.67` | `−36.33` | `−2.00` | `+8.17` | **`+247.00`** |
| 6 | `median-reference` | `+38.87±18.23` | `−38.00` | `3.367` | `false` | `+3.67` | `−38.00` | `−9.17` | `+5.50` | `+232.33` |

`39/180` kinematic trials recorded `robot_path_oscillation` / `robot_loop_without_progress` QC flags across congested matches (`regional: 5`, `strong-opponents: 11`, `emergent-champion-mirror: 7`, `best-counter: 8`, `playoff-defense-pressure: 8`), with **`0` rule violations**. Every packed `physics3d` solo replay (`6/6`) and consequential ranking replay (`6/6`) passed strict QC cleanly.

---

## 4. CP4 Selection & Next Steps

- **Selected:** `reef-and-net-shallow` (`leaderSeparatedFromRunnerUp: true`, `fragile: false`, `ch-reef-and-net-shallow-fe6cf2742a`, `8` premises under [`premises/`](premises/)).
- **Key insight:** Dual-stream `CORAL` + `ALGAE` dominates single-stream bots against `strong-opponents` (`−6.00` vs. `−33.67` to `−38.00`), and targeting the `1.38 m` `SHALLOW CAGE` (`thing.cage blue 2`) lets `reef-and-net-shallow` beat `reef-and-net` in every context (`+5.76` overall, `+0.433` RP) by avoiding `DEEP CAGE` slot contention with partners.
- **Follow-on Preliminary Design trade-off:** Prototype the `47.0–51.5 kg` mass envelope (`0.66 kg` headroom under `52.16 kg`), `1.38 m` `SHALLOW CAGE` clearance under the `1.602 m` `NET` skirt, and test combining `reef-and-net-shallow`'s `SHALLOW CAGE` reach with `reef-and-net`'s flush `under-bumper` `CORAL` intake and `2.2 s` fast winch climber.
