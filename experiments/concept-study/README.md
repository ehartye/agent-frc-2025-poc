# 2025 concept study

Three conceptual candidates for the provisional role in [strategy.md](../../kickoff/strategy.md): an independent REEF scorer that climbs to a DEEP CAGE. Agent FRC 0.174.0 (`256b127`), kernel `bb374cc`, kinematic matches on the native 2025 field ([reefscape.json](../../kickoff/scenario/reefscape.json)). The margin is BLUE minus RED match points, with the candidate in B1 and three seeded median cyclers as RED. Every study is pinned by sha256 and was written by [build_studies.py](../../scripts/build_studies.py).

## Candidates

| Candidate | What it is | concept-check |
| --- | --- | --- |
| [reef-and-net](../../kickoff/concepts/reef-and-net.json) | CORAL on L1–L4, plus REEF and mark ALGAE placed in the NET; DEEP CAGE climb; 48–52 kg | Passes; mass margin 0.16 kg |
| [l4-express](../../kickoff/concepts/l4-express.json) | CORAL-only, fast two-stage elevator to L4; DEEP CAGE climb; 46–51 kg | Passes |
| [low-reef-sprinter](../../kickoff/concepts/low-reef-sprinter.json) | CORAL on L1–L3 only, short and fast (5.0 m/s); DEEP CAGE climb; 40–46 kg | Passes |

All three start from the seeded median cycler's calibration (intake 0.3 s, placement about 0.4 s), which is faster than a typical regional robot. Read the margins as role comparisons, not as predicted scores.

## Why the context has weak partners

With median partners the alliance fills all 36 L2–L4 BRANCHES and uses up its CORAL, so the B1 robot barely moves the margin. Studies A, A2 and C therefore give B1 two rookie kit workhorses (the `weak` partner set). Study B varies the partners itself.

## Results

### A: break-evens on the deciding rates ([study](study-a-break-even.json), [results](results-a.json), 4 seeds)

| Rank | Candidate | Mean margin | Paired SE |
| --- | --- | --- | --- |
| 1 | reef-and-net | −11.0 | 2.8 |
| 2 | l4-express | −23.0 | 3.0 |
| 3 | low-reef-sprinter | −24.0 | 1.4 |

The leader is separated from the runner-up and the ranking is not fragile. No break-even fell inside A's ranges:
- **reef-and-net** stayed ahead with ALGAE intake or NET placement up to 4 s.
- **l4-express** never caught up:
  - with CORAL placement at 0.4, 1.5 or 3.0 s it scored −23, −28 and −31;
  - with a climb of 4, 8 or 14 s it scored −23, −23 and −34.
- **low-reef-sprinter** never caught up either, over top speeds of 3.6–5.0 m/s or CORAL intake of 0.3–2.0 s.

Steps smaller than about 5 points are within seed noise (seed spread 6–12).

### A2: wider sweeps ([study](study-a2-wide-break-even.json), [results](results-a2.json), 4 seeds)

| Quantity (base) | Values: margin | Break-even |
| --- | --- | --- |
| reef-and-net ALGAE intake s/piece (0.6) | 0.6: −11, 6: −29, 10: −38, 15: −50.5 | **Between 4 and 6 s**: study A's 4 s cell is still competitive (−19.5 against −23), and 6 s is not. A2 alone reports a bracket of 0.6–6 s, an interpolated 4.2 s and a bootstrap interval of 6–10 s. That interval uses grid values only, so it sits above the point estimate. |
| reef-and-net CORAL placement s/piece (0.45) | 0.45: −11, 2: −10, 4: −9.75 | None up to 4 s |
| l4-express top speed m/s (4.4) | 4.4: −23, 5.2: −26.5, 6.0: −20.5 | Never overtakes |

reef-and-net's lead rests on its ALGAE stream. It holds while pulling an ALGAE takes under 4–6 s, and its CORAL placement speed barely matters in this context. Driving faster does not make a CORAL-only robot competitive.

### B: partner versatility ([study](study-b-partners.json), [results](results-b.json), 3 seeds)

Lift is the candidate's margin minus the seeded median cycler's (`median-reference`) with the same partners. "Resolved" means the paired 95 % interval excludes zero.

| Partner set | reef-and-net | l4-express | low-reef-sprinter |
| --- | --- | --- | --- |
| weak (two rookie kit bots) | +5.7 | −6.7 | −8.7 (resolved) |
| mid (two median cyclers) | **+17.3 (resolved)** | −6.7 | −3.3 |
| strong (two elite CORAL and ALGAE cyclers) | **−14.3 (resolved)** | −14.0 | −6.0 |
| mixed (one strong, one kit) | +1.3 | +4.7 | −2.3 |
| same-role (two copies of itself) | +11.7 | −2.0 | **−38.0 (resolved)** |
| Mean lift / spread | +2.5 / 31.7 | −5.7 / 18.7 | −5.1 / 6.3 |

- **reef-and-net** adds most with median partners and loses with strong partners that also take ALGAE for the NET: two robots competing for the same ALGAE. It is the most partner-sensitive candidate (signal-to-noise 3.2).
- **l4-express** has no resolved difference from the median reference in any set. It has the same drive, a faster lift (2.2 against 1.4 m/s) and a slower climb (4 s against 2.5 s). Which of these costs it the margin was not isolated.
- **low-reef-sprinter** is worst with weak partners and collapses with copies of itself, since no robot then reaches L4.

The first study B run is kept as [results-b-seeded-strong.json](results-b-seeded-strong.json). It used the seeded strong cycler, which stalls holding an ALGAE it cannot release over the NET (margins −100 to −157), and a `ferry` set that repeated `mid` exactly. Both are fixed or removed here.

### C: CORAL STATION interval ([study](study-c-supply.json), [results](results-c.json), 4 seeds)

| Seconds between drops (native 2.5) | reef-and-net | l4-express | low-reef-sprinter |
| --- | --- | --- | --- |
| 2.5 | −11.0 | −23.0 | −24.0 |
| 4 | −5.3 | −27.0 | −22.5 |
| 6 | +12.3 | −15.0 | −10.0 |
| 9 | +12.8 | −16.0 | −16.8 |

reef-and-net stays the leader across the whole range, with no break-even, and its lead grows as CORAL gets scarcer: ALGAE does not come from the stations.

## Reading

- **reef-and-net** leads in every study context except strong ALGAE-capable partners. Its deciding assumption is ALGAE handling under 4–6 s a piece. Against the median reference it is resolved-better only with mid partners (mean lift +2.5, spread 31.7). Its risks:
  - mass: 0.16 kg inside the 52.16 kg limit at the top of its range;
  - partners that also work the NET.
- **l4-express** is the simplest high-reach robot. It shows no resolved difference from a median cycler here.
- **low-reef-sprinter** is the lightest and cheapest. It depends on partners that reach L4.

## Limits of this evidence

- The concept engine plays one 166 s match model. Placement and ALGAE removal from the REEF are timed, not physically simulated.
- `liftRate` and reach heights cannot be swept in a study (logged to the Agent FRC backlog in the project wiki), so "how much L4 reach is worth" is shown only by the two candidates, not as a break-even.
- The seeded cast needed project repairs to play 2025 ([extend_scenario.py](../../scripts/extend_scenario.py)), and parallel runs needed a process-local shim ([pool_shim](../../scripts/pool_shim/sitecustomize.py)).
