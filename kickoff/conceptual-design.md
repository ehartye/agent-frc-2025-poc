# 2025 REEFSCAPE Conceptual Design: Candidate Pool & Evaluation

Season `2025` REEFSCAPE conceptual design review locked through `CP1–CP4` (`reef-and-net` selected in [`concept-selection.json`](concept-selection.json), ready for `concept:promote` to Preliminary Design 1.0) on kernel `972af0a4a0eeb21f1cde0302032cf483f664017f`. All studies, 3D MuJoCo replays, and interactive pages are built from [`scripts/build_scenario.py`](../scripts/build_scenario.py), [`scripts/build_graph.py`](../scripts/build_graph.py), [`scripts/build_concepts.py`](../scripts/build_concepts.py), and [`scripts/build_studies.py`](../scripts/build_studies.py) and published in [`docs/concept/index.html`](../docs/concept/index.html).

---

## 1. Concept of Operations (ConOps)

- **Provisional role:** **independent REEF scorer with optional REEF ALGAE into `NET`/`PROCESSOR` and `BARGE` `CAGE` climb** ([`strategy.md`](strategy.md)).
- **Match timeline (`156 s` simulation / `150 s` match clock):**
  - `AUTO` (`0–15 s`): cross starting line (`award.leave`, `3 pts`), place preloaded `CORAL` on `L4` (`7 pts`; `L3` `6 pts` on `low-reef-sprinter`), and cycle nearby field marks/chutes or `REEF` `ALGAE` (`NET` `4 pts` / `PROCESSOR` `6 pts`).
  - `TELEOP` (`18–153 s`): cycle `CORAL` from `CORAL STATION` chutes (`29` drops per station every `2.1 s`, `2` stations per alliance) and `6` field marks to open `REEF` branches (`L4` `5 pts`, `L3` `4 pts`, `L2` `3 pts`, `L1 TROUGH` `2 pts`), with `1` `CORAL` cap per branch (`maxPieces: 1`). When `CORAL` slots are contested or `REEF` branches saturate, dual-stream candidates extract `1.05 m` / `1.35 m` `REEF` `ALGAE` for the `NET` (`4 pts`) or `PROCESSOR` (`6 pts`, returning an `ALGAE` to the opponent side), while robots fall back to legal `defend_zone` shadow patrol (`pin_margin_frac: 0.78`) if all stations/stock are exhausted or partner-claimed.
  - `END GAME` (`last ~16–18 s`): dock and climb an unoccupied `BARGE` `CAGE` (`DEEP CAGE` at `0.689 m`, `12 pts`; `SHALLOW CAGE` at `1.375 m` under the `1.602 m` `NET`, `6 pts` or `12 pts` on `reef-and-net-shallow` clearance) to push alliance `BARGE` points toward `BARGE RP` (`>= 14 pts`).

---

## 2. Candidate Pool & Assumed Parameters

All candidates start from the project's repaired `median-cycler` calibration in [`cast/bots/median-cycler.json`](cast/bots/median-cycler.json) and pass `concept:check` ([`experiments/concept-check/`](../experiments/concept-check/l4-express.json), `5/5` `valid: true`, `0` rule violations). All geometry, mass, speed, and cadence values below are labelled `assumed` pending physical prototyping:

| Parameter | `reef-and-net` | `l4-express` | `low-reef-sprinter` | `reef-and-net-shallow` (opp.) | `median-reference` |
| --- | --- | --- | --- | --- | --- |
| Frame / bumper (`m`) | `0.70 × 0.70` (`0.86` bumper) | `0.70 × 0.70` (`0.86` bumper) | `0.70 × 0.70` (`0.86` bumper) | `0.70 × 0.70` (`0.86` bumper) | `0.70 × 0.70` (`0.86` bumper) |
| Stowed / Max height (`m`) | `0.62 / 2.35` | `0.62 / 2.05` | `0.62 / 1.40` | `0.62 / 2.35` | `0.62 / 1.95` |
| Mass range (`kg`, assumed) | `47.0–51.5` | `46.0–51.0` | `40.0–46.0` | `47.0–51.5` | `42.8–48.0` |
| Top speed / accel | `4.0 m/s`, `4.2 m/s²` | `4.4 m/s`, `4.5 m/s²` | `5.0 m/s`, `5.5 m/s²` | `4.0 m/s`, `4.2 m/s²` | `4.4 m/s`, `4.5 m/s²` |
| `CORAL` reach / cadence | `L1–L4` (`0.40–1.95 m`), `0.35 s`, `3.0 m/s` lift | `L1–L4` (`0.40–1.95 m`), `0.40 s`, `2.2 m/s` lift | `L1–L3` (`0.40–1.30 m`), `0.35 s`, `1.6 m/s` lift | `L1–L4` (`0.40–1.95 m`), `0.35 s`, `3.0 m/s` lift | `L1–L4` (`0.40–1.90 m`), `0.40 s`, `1.8 m/s` lift |
| `ALGAE` intake / `NET` port | `0.45 m`, `0.00–1.45 m`, `0.6 s` / `NET` `0.30–2.30 m`, `0.6 s`, `0.92` acc. | None | None | Same as `reef-and-net` | None |
| Shared carriage handoff | `0.65 s` transfer, `240 °/s` yaw | `0.15 s` transfer, `280 °/s` yaw | `0.15 s` transfer, `280 °/s` yaw | `0.65 s` transfer, `240 °/s` yaw | `0.15 s` transfer, `280 °/s` yaw |
| Endgame climb | `DEEP CAGE` (`0.75 m` reach, `4.5 s`) | `DEEP CAGE` (`0.75 m` reach, `4.0 s`) | `DEEP CAGE` (`0.75 m` reach, `4.0 s`) | `SHALLOW CAGE` (`thing.cage blue 2`, `1.38 m` reach, `4.5 s`) | `DEEP CAGE` (`0.75 m` reach, `3.0 s`) |

**Assumed parameters to prototype first:**
1. **`reef-and-net` (`47.0–51.5 kg`, `0.6 s` ALGAE intake, `0.6 s` NET flick):** verify packaging of both `CORAL` and `ALGAE` mechanisms under the `52.16 kg` (`limit.r103`) cap (`0.66 kg` margin at `51.5 kg`) and confirm `ALGAE` pickup + `NET` cycle times stay well below their `~2.4–4.0 s` break-even threshold.
2. **`reef-and-net-shallow` (`1.38 m` reach under `1.602 m` `NET`):** verify overhead clearance below the `1.602 m` `NET` skirt when latching `thing.cage blue 2` (`1.375 m`).
3. **`l4-express` (`2.2 m/s` continuous two-stage lift):** verify elevator rigging speed and stability without tipping during fast reversals.

---

## 3. Solo 3D Foundation & Per-Opportunity 3D Studies (`physics3d --strict-qc`)

Across the five 3D MuJoCo studies, **`0` rule violations** occurred and **`soloExpectation.allPassed === true`** on every solo study ([`solo-evaluation.md`](solo-evaluation.md)), with **`28` packed 3D replays** (`28/28` `qcPassed: true`) in [`artifacts/showcase/replays/manifest.json`](../artifacts/showcase/replays/manifest.json).

### 3.1 Solo 3D Foundation ([`results/solo-scoring.json`](results/solo-scoring.json), [page](results/solo-scoring.html))

`12` matches (`4` candidates × `3` seeds) on kernel `972af0a4a0eeb21f1cde0302032cf483f664017f`, **`12/12` QC PASS**, `0` violations, `4/4` `soloExpectation` PASS:

| Rank | Candidate | Solo 3D mean margin | 95% CI | Mean RP | Highlights |
| ---: | --- | ---: | --- | ---: | --- |
| 1 | `reef-and-net` | **+158.00** | 146.61 to 169.39 | 3.0 | `L4` + `L3` `CORAL`, `NET` `ALGAE`, `DEEP CAGE` (`fragile: false`) |
| 2 | `median-reference` | **+130.67** | 121.94 to 139.39 | 3.0 | Repaired `median-cycler` baseline |
| 3 | `l4-express` | **+129.00** | 120.39 to 137.61 | 3.0 | Pure `CORAL` `L4`/`L3` + `DEEP CAGE` |
| 4 | `low-reef-sprinter` | **+108.00** | 96.61 to 119.39 | 3.0 | `L1–L3` `CORAL` + `DEEP CAGE` |

### 3.2 Reef Levels & CORAL RP ([`results/reef-levels-coral-rp.json`](results/reef-levels-coral-rp.json), [page](results/reef-levels-coral-rp.html))

`12` matches across `solo` and `reef-coral-rp` (`11/12` QC PASS; `1` opponent `R1`/`R2` pitch collision in `l4-express` `s2`, `0` focal failures, `6/6` replays QC PASS):

| Rank | Candidate | Mean margin | Solo | `reef-coral-rp` | Mean RP | Bonus RP rates |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `reef-and-net` | **+93.00** | +164.0 | +22.0 | 4.00 | `50%` `CORAL RP`, `50%` `BARGE RP` |
| 2 | `l4-express` | **+80.75** | +130.5 | +31.0 | 3.75 | `25%` `CORAL RP`, `50%` `BARGE RP` |
| 3 | `low-reef-sprinter` | **+45.75** | +104.0 | −12.5 | 2.50 | `50%` `CORAL RP`, `50%` `BARGE RP` |

### 3.3 ALGAE `NET` vs. `PROCESSOR` ([`results/algae-net-vs-processor.json`](results/algae-net-vs-processor.json), [page](results/algae-net-vs-processor.html))

`8` matches across `net-priority` and `processor-priority`, **`8/8` QC PASS**, `0` violations, `minInwardFacingDot: 0.952`:

| Rank | Candidate | Mean margin | `net-priority` | `processor-priority` | Exercised awards |
| ---: | --- | ---: | ---: | ---: | --- |
| 1 | `reef-and-net` | **+171.25** | +164.0 | +178.5 | `NET` (`16` auto + `20` teleop) / `PROCESSOR` (`24` auto + `30` teleop) |
| 2 | `l4-express` | **+129.75** | +130.5 | +129.0 | `CORAL`-only baseline (`L3`/`L4` + `DEEP CAGE`) |

### 3.4 `BARGE` Climb Levels ([`results/barge-climb-levels.json`](results/barge-climb-levels.json), [page](results/barge-climb-levels.html))

`12` matches across `solo` and `alliance-barge-rp` (`6/6` solo QC PASS, `4/6` alliance QC PASS — `2` `seed 1` `B2` reversal flags at `(0.43, -0.83)`, `6/6` packed replays QC PASS):

| Rank | Variant | Mean margin | Solo | `alliance-barge-rp` | Mean RP | Climb outcome |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `reef-and-net-shallow` | **+113.75** | +149.0 | +78.5 | 3.75 | Latches `thing.cage blue 2` (`1.375 m`, `award.shallow-cage`), `50%` `CORAL RP`, `25%` `BARGE RP` |
| 2 | `l4-express-deep` | **+69.00** | +129.0 | +9.0 | 3.50 | Latches `thing.cage blue 1/3` (`0.689 m`, `award.deep-cage`), `50%` `BARGE RP` |
| 3 | `l4-express-no-climb` | **+62.00** | +125.0 | −1.0 | 2.25 | Pure cycling (`0%` focal climb) |

### 3.5 `CORAL STATION` Chute Routes ([`results/coral-station-routes.json`](results/coral-station-routes.json), [page](results/coral-station-routes.html))

`12` matches across `chute-feed` (no floor `CORAL` marks) and `solo`, **`12/12` QC PASS**, `0` violations, `minInwardFacingDot: 0.952`:

| Rank | Candidate | Mean margin | `chute-feed` | `solo` | `95% CI` |
| ---: | --- | ---: | ---: | ---: | --- |
| 1 | `median-reference` | **+123.50** | +120.0 | +127.0 | 115.13 to 131.87 |
| 2 | `l4-express` | **+122.75** | +115.0 | +130.5 | 107.80 to 137.70 |
| 3 | `low-reef-sprinter` | **+99.00** | +94.0 | +104.0 | 89.02 to 108.98 |

---

## 4. Comparative Ranking & Sensitivity Sweeps (`soloFoundation.verified: true`)

All four comparative studies are gated on `--solo-foundation kickoff/results/solo-scoring.json --require-solo-foundation --strict-qc` (`soloFoundation.verified: true`, `0` rule violations).

### 4.1 Multi-Context Ranking ([`results/ranking.json`](results/ranking.json), [page](results/ranking.html), `72` matches, `70/72` QC PASS, `0` violations, `4/4` 3D replays QC PASS)

| Rank | Candidate | Mean margin | `95% CI` | Weak partners | Mid partners | Strong opponents | Mean RP | `CORAL` / `BARGE` RP | Pareto |
| ---: | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | `reef-and-net` | **+15.83** | +6.62 to +25.05 | **+20.67** | **+32.50** | **−5.67** | **4.06** | `100%` / `66.7%` | `true` |
| 2 | `l4-express` | **−8.11** | −18.74 to +2.52 | +8.33 | +2.67 | −35.33 | 2.83 | `100%` / `66.7%` | `true` |
| 3 | `median-reference` | **−9.56** | −19.22 to +0.10 | +3.67 | +1.00 | −33.33 | 2.95 | `100%` / `66.7%` | `true` |
| 4 | `low-reef-sprinter` | **−24.06** | −35.13 to −12.98 | −30.33 | +3.33 | −45.17 | 2.06 | `66.7%` / `66.7%` | `true` |

`reef-and-net` is the **statistically separated `#1` candidate** (`95% CI [+6.62, +25.05]` well above `#2` `[−18.74, +2.52]`), earning `4.06` mean RP (`+1.11` RP over `median-reference`, `fragile: false`).

### 4.2 Break-Even Parameter Sweeps ([`results/break-even.json`](results/break-even.json), [page](results/break-even.html), `72` matches, `66/72` QC PASS)

`reef-and-net` leads overall (**`+32.25`**, `4.50` RP vs. `median-reference` `+1.50`, `l4-express` `−7.00`, `low-reef-sprinter` `−13.50`):

- **`reef-and-net` `ALGAE` intake (`0.6 → 5.5 s/piece`):** `0.6 s` (`+21.5` weak / `+43.0` mid), `2.0 s` (`+9.0` / `+42.0`), `4.0 s` (`−17.0` / `+8.0`), `5.5 s` (`−21.5` / `+23.0`). Even at `4.0–5.5 s`, `reef-and-net` stays ahead with mid partners (`+8` to `+23` vs `−16`), while dropping below `l4-express` (`+2`) in weak-partner matches between `2.0` and `4.0 s`.
- **`reef-and-net` `NET` placement (`0.6 → 5.5 s/piece`):** `0.6 s` (`+21.5` / `+43.0`), `2.0 s` (`+12.5` / `+41.0`), `4.0 s` (`+8.5` / `+37.0`), `5.5 s` (`−5.5` / `+28.0`) — stays positive in mid-partner matches across the entire `0.6–5.5 s` range.
- **`l4-express` lift rate (`0.7–2.2 m/s`) & climb time (`4–6 s`):** `−4` to `+2` weak / `−16` to `−5` mid (`never overtakes`).
- **`low-reef-sprinter` top speed (`3.6–5.0 m/s`) & cadence (`0.35–3.0 s`):** stays negative in weak-partner matches (`−42` to `−25`) because missing `L4` reach caps alliance score.

### 4.3 Partner Versatility ([`results/partners.json`](results/partners.json), [page](results/partners.html), `64` matches, `62/64` QC PASS)

| Rank | Candidate | Mean margin | Weak | Strong | Mixed | Same-role | Mean RP |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `reef-and-net` | **+33.38** | **+25.25** | +39.00 | +30.50 | **+38.75** | **4.75** |
| 2 | `l4-express` | **+19.19** | +6.00 | +27.50 | **+40.75** | +2.50 | 4.13 |
| 3 | `median-reference` | **+14.56** | +16.50 | +23.25 | +27.00 | −8.50 | 4.19 |
| 4 | `low-reef-sprinter` | **+7.25** | −24.00 | **+48.00** | +33.50 | −28.50 | 2.75 |

`reef-and-net` is positive across all four partner sets (`+25.25` to `+39.00`, `4.75` RP), whereas `low-reef-sprinter` thrives only alongside strong `L4`-capable partners (`+48.00`) and collapses with weak (`−24.00`) or same-role (`−28.50`) partners.

### 4.4 `CORAL STATION` Drop Interval Sensitivity ([`results/supply.json`](results/supply.json), [page](results/supply.html), `64` matches, `63/64` QC PASS)

| Candidate | `2.1 s` (native) | `4.0 s` | `6.0 s` | `9.0 s` | Mean RP |
| --- | ---: | ---: | ---: | ---: | ---: |
| `reef-and-net` | **+25.25** | **+13.75** | **+7.25** | **+4.50** | **4.00** |
| `median-reference` | +16.50 | +8.00 | −5.25 | −15.00 | 4.00 |
| `l4-express` | +6.00 | +2.00 | −1.50 | −8.50 | 3.50 |
| `low-reef-sprinter` | −24.00 | −26.00 | −33.00 | −38.50 | 0.00 |

`reef-and-net` stays positive and `#1` at every `CORAL STATION` interval (`2.1 s` through `9.0 s`) because `REEF` `ALGAE` (`NET`/`PROCESSOR`) keeps scoring when `CORAL` supply slows down.

---

## 5. CP4 Selection (`reef-and-net` — Approved for Preliminary Design)

The `2025 Strategy Subteam` locked **`#1 reef-and-net`** in [`kickoff/concept-selection.json`](concept-selection.json) (`CP1–CP4` `approved` on kernel `972af0a4a0eeb21f1cde0302032cf483f664017f`, `8` accepted preliminary-design premises in [`kickoff/premises/`](premises/), ready for `concept:promote` to Preliminary Design 1.0). `reef-and-net` leads `solo-scoring` (`+158.00`, `12/12` strict-qc PASS), `ranking` (`+15.83`, `95% CI [+6.62, +25.05]`, `4.06` RP), `break-even` (`+32.25`), `partners` (`+33.38`, `4.75` RP), `supply` (`+25.25` to `+4.50` across all 4 chute intervals), `reef-levels-coral-rp` (`+93.00`), and `algae-net-vs-processor` (`+171.25`), while its `1.38 m` shallow-cage variant leads `barge-climb-levels` (`+113.75`). Primary preliminary-design premise to hold and prototype first: the `47.0–51.5 kg` mass envelope (`0.66 kg` headroom under `52.16 kg` `limit.r103`) alongside dual-stream `CORAL` + `REEF` `ALGAE` packaging and `ALGAE` pickup/`NET` cycle times.
