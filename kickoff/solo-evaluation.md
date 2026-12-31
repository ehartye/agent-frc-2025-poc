# 2025 Solo Study Expected vs. Actual Audit

Result: **all 6 candidates in `solo-scoring` (`physics3d --strict-qc`, kernel `f9e87f9`) pass `soloExpectation` (`6/6`, `allPassed: true`)**, with `qcPassed: true`, `0` rule violations (`totalViolations: 0`), `0` `robot_path_oscillation` failures across solo runs, `matchQc.humanPlayers` passing (`minInwardFacingDot` `0.964` in solo, `0.833` in 6-robot alliance runs), and all packed solo audit invariants passing in [`results/solo-expectation.json`](results/solo-expectation.json).

With kernel `f9e87f9`'s pre-match selectable Deep vs Shallow cage configuration, `reef-and-net-shallow` now receives **`award.shallow-cage` (`6.0` pts)** instead of the prior distorted `award.deep-cage` (`12.0` pts).

## `solo-scoring` Packed Solo Foundation Audit (`6/6` PASS, `18/18` Trials QC PASS)

| Run | Candidate | Expected (Range) | Actual (Delta) | Lane summary | Reversals (sharp / uncmd) | Min HP dot | Climb (`pts`) | Checks | Explanation |
| --- | --- | ---: | ---: | --- | ---: | ---: | --- | --- | --- |
| `solo-reef-and-net-s2` | `reef-and-net` | 136.6 (95.6–177.6) | 161.0 (+24.4) | `direct` | 14 / 2 | 0.964 | `DEEP CAGE` (`12`) | PASS | `PASS: actual 161.0 pts vs expected 136.6 [95.6, 177.6] (direct).` |
| `solo-l4-express-s2` | `l4-express` | 128.4 (89.9–166.9) | 139.0 (+10.6) | `direct` | 7 / 0 | 0.964 | `DEEP CAGE` (`12`) | PASS | `PASS: actual 139.0 pts vs expected 128.4 [89.9, 166.9] (direct).` |
| `solo-low-reef-sprinter-s1` | `low-reef-sprinter` | 105.4 (73.8–137.0) | 113.0 (+7.6) | `direct` | 7 / 0 | 0.964 | `DEEP CAGE` (`12`) | PASS | `PASS: actual 113.0 pts vs expected 105.4 [73.8, 137.0] (direct).` |
| `solo-reef-and-net-shallow-s1` | `reef-and-net-shallow` | 132.2 (92.5–171.9) | 157.0 (+24.8) | `direct` | 20 / 0 | 0.964 | `SHALLOW CAGE` (`6`) | PASS | `PASS: actual 157.0 pts vs expected 132.2 [92.5, 171.9] (direct).` |
| `solo-algae-net-specialist-s2` | `algae-net-specialist` | 126.9 (88.8–165.0) | 164.0 (+37.1) | `direct` | 24 / 3 | 0.964 | `DEEP CAGE` (`12`) | PASS | `PASS: actual 164.0 pts vs expected 126.9 [88.8, 165.0] (direct).` |
| `solo-median-reference-s2` | `median-reference` | 114.8 (80.4–149.2) | 139.0 (+24.2) | `direct` | 2 / 0 | 0.964 | `DEEP CAGE` (`12`) | PASS | `PASS: actual 139.0 pts vs expected 114.8 [80.4, 149.2] (direct).` |

## Solo Scoring Means (`results/solo-scoring.json`, 3 seeds each, `physics3d --strict-qc`)

- `algae-net-specialist`: `+163.00` mean (`95% CI 158.70–167.30`, `award.deep-cage: 12.0`)
- `reef-and-net`: `+162.00` mean (`95% CI 157.70–166.30`, `award.deep-cage: 12.0`)
- `reef-and-net-shallow`: `+157.67` mean (`95% CI 150.08–165.26`, `award.shallow-cage: 6.0`)
- `l4-express`: `+139.00` mean (`95% CI 139.00–139.00`, `award.deep-cage: 12.0`)
- `median-reference`: `+139.00` mean (`95% CI 131.55–146.45`, `award.deep-cage: 12.0`)
- `low-reef-sprinter`: `+111.67` mean (`95% CI 105.93–117.40`, `award.deep-cage: 12.0`)

## Prior Opportunity 3D Studies (Retained Baseline Context, Kernel `5988904c`/`9cf882b8`)

- **[`results/algae-net-vs-processor.json`](results/algae-net-vs-processor.json)** (`8/8` QC PASS, `0` violations, `soloExpectation.allPassed: true`)
- **[`results/coral-station-routes.json`](results/coral-station-routes.json)** (`12/12` QC PASS, `0` violations, `soloExpectation.allPassed: true`)
- **[`results/barge-climb-levels.json`](results/barge-climb-levels.json)** (`6/6` solo QC PASS, `soloExpectation.allPassed: true`)
- **[`results/reef-levels-coral-rp.json`](results/reef-levels-coral-rp.json)** (`6/6` solo QC PASS, `soloExpectation.allPassed: true`)
