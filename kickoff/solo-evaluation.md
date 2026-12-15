# 2025 Solo Study Expected vs. Actual Audit

Result: **all 5 solo-containing 3D MuJoCo studies (`solo-scoring`, `reef-levels-coral-rp`, `algae-net-vs-processor`, `barge-climb-levels`, `coral-station-routes`) pass `soloExpectation` (`allPassed: true`)**, with `0` rule violations (`totalViolations: 0`), `0` `robot_path_oscillation` failures across solo runs, `matchQc.humanPlayers` passing (`minInwardFacingDot` `0.952–0.964` in solo, `0.833` in 6-robot alliance runs), and all packed solo audit invariants passing (`soloAudit.allChecksPassed === true` in [`results/solo-expectation.json`](results/solo-expectation.json)).

## `solo-scoring` Packed Solo Foundation Audit (`4/4` PASS, `12/12` Trials QC PASS)

| Run | Candidate | Expected (Range) | Actual (Delta) | Lane summary | Reversals (sharp / uncmd) | Min HP dot | Climb (`pts`) | Checks | Explanation |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| `solo-reef-and-net-s1` | `reef-and-net` | 127.5 (89.3–165.7) | 164.0 (+36.5) | `direct` | 7 / 0 | 0.964 | `DEEP CAGE` (`12`) | PASS | `PASS: actual 164.0 pts vs expected 127.5 [89.3, 165.7] (direct).` |
| `solo-l4-express-s3` | `l4-express` | 119.1 (83.4–154.8) | 127.0 (+7.9) | `direct` | 1 / 0 | 0.964 | `DEEP CAGE` (`12`) | PASS | `PASS: actual 127.0 pts vs expected 119.1 [83.4, 154.8] (direct).` |
| `solo-median-reference-s3` | `median-reference` | 114.8 (80.4–149.2) | 127.0 (+12.2) | `direct` | 2 / 1 | 0.964 | `DEEP CAGE` (`12`) | PASS | `PASS: actual 127.0 pts vs expected 114.8 [80.4, 149.2] (direct).` |
| `solo-low-reef-sprinter-s3` | `low-reef-sprinter` | 98.8 (69.2–128.4) | 104.0 (+5.2) | `direct` | 3 / 0 | 0.964 | `DEEP CAGE` (`12`) | PASS | `PASS: actual 104.0 pts vs expected 98.8 [69.2, 128.4] (direct).` |

## Solo Results Across All 5 Opportunity & Foundation 3D Studies (`physics3d --strict-qc`)

- **[`results/solo-scoring.json`](results/solo-scoring.json)** (`12/12` QC PASS, `0` violations, `soloExpectation.allPassed: true`):
  - `reef-and-net`: `+161.67` mean (`95% CI 151.63–171.71`)
  - `l4-express`: `+129.33` mean (`95% CI 119.29–139.37`)
  - `median-reference`: `+127.00` mean (`95% CI 117.06–136.94`)
  - `low-reef-sprinter`: `+104.00` mean (`95% CI 96.55–111.45`)
- **[`results/algae-net-vs-processor.json`](results/algae-net-vs-processor.json)** (`8/8` QC PASS, `0` violations, `soloExpectation.allPassed: true`):
  - `reef-and-net`: `+164.0` (`net-priority`, exercising `NET` `16` auto + `20` teleop), `+178.5` (`processor-priority`, exercising `PROCESSOR` `24` auto + `30` teleop)
  - `l4-express`: `+130.5` (`net-priority`), `+129.0` (`processor-priority`)
- **[`results/coral-station-routes.json`](results/coral-station-routes.json)** (`12/12` QC PASS, `0` violations, `soloExpectation.allPassed: true`, `minInwardFacingDot: 0.952`):
  - `median-reference`: `+120.0` (`chute-feed`), `+127.0` (`solo`)
  - `l4-express`: `+115.0` (`chute-feed`), `+130.5` (`solo`)
  - `low-reef-sprinter`: `+94.0` (`chute-feed`), `+104.0` (`solo`)
- **[`results/barge-climb-levels.json`](results/barge-climb-levels.json)** (`6/6` solo QC PASS, `soloExpectation.allPassed: true`):
  - `reef-and-net-shallow`: `+149.0` solo (`thing.cage blue 2` at `1.375 m`, `award.shallow-cage` latched at `140.3 s` in seed 1)
  - `l4-express-deep`: `+129.0` solo (`thing.cage blue 1` at `0.689 m`, `award.deep-cage` latched at `141.9 s` in seed 1)
  - `l4-express-no-climb`: `+125.0` solo (pure cycling, `0` climb)
- **[`results/reef-levels-coral-rp.json`](results/reef-levels-coral-rp.json)** (`6/6` solo QC PASS, `soloExpectation.allPassed: true`):
  - `reef-and-net`: `+164.0` solo, `l4-express`: `+130.5` solo, `low-reef-sprinter`: `+104.0` solo
