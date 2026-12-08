# 2025 concept study (rerun 4)

Three conceptual candidates for the provisional role in [strategy.md](../../kickoff/strategy.md): an independent REEF scorer that climbs to a DEEP CAGE. They ran on Agent FRC 0.176.0 (`9e69506`) and kernel `bd608d1`, in kinematic matches on the native 2025 field ([reefscape.json](../../kickoff/scenario/reefscape.json)).

The margin is BLUE minus RED match points. The candidate plays B1, and RED is three of the cast's median cyclers. Every study is pinned by sha256 and written by [build_studies.py](../../scripts/build_studies.py). The 344 matches took about 26 minutes on 7 workers, with the other season reruns running on the same machine. Every trial reproduced rerun 3's score exactly (0.175.0, same kernel).

## Candidates

| Candidate | What it is | concept-check (R103 mass margin) |
| --- | --- | --- |
| [reef-and-net](../../kickoff/concepts/reef-and-net.json) | CORAL on L1–L4, ALGAE (REEF, marks) placed in the NET, DEEP CAGE climb; 47–51.5 kg | Pass (0.66 kg) |
| [l4-express](../../kickoff/concepts/l4-express.json) | CORAL only, fast two-stage elevator to L4 (lift 2.2 m/s), DEEP CAGE climb; 46–51 kg | Pass (1.16 kg) |
| [low-reef-sprinter](../../kickoff/concepts/low-reef-sprinter.json) | CORAL on L1–L3 only, short and fast (5.0 m/s), DEEP CAGE climb; 40–46 kg | Pass (6.16 kg) |

[Check results](../concept-check/reef-and-net.json). All three start from the project cast's median cycler: intake 0.3 s and placement about 0.4 s, which is faster than a typical regional robot. Read the margins as role comparisons, not as predicted scores.

## A: break-evens in two contexts ([study](study-a-break-even.json), [results](results-a.json), 6 seeds)

| Rank | Candidate | Mean | Weak partners | Mid partners | Paired SE |
| --- | --- | --- | --- | --- | --- |
| 1 | reef-and-net | −2.8 | −18.7 | +13.2 | 5.4 |
| 2 | l4-express | −14.7 | −23.3 | −6.0 | 3.5 |
| 3 | low-reef-sprinter | −29.0 | −61.0 | +3.0 | 9.9 |

The leader is separated from the runner-up. The ranking is flagged fragile, and both confirmed flips are the ALGAE break-even below.

| Quantity (base) | Values: mean margin | Break-even |
| --- | --- | --- |
| reef-and-net ALGAE intake, s per piece (0.6) | 0.6: −2.8, 3: −18.6, 6: −42.5, 10: −45.2 | **Between 0.6 and 6 s**: tied with l4-express at 3 s (within noise), l4-express leads from 6 s (confirmed). The tool's 2.4 s interpolation sits below its own 3–6 s bootstrap interval. |
| reef-and-net NET placement, s per piece (0.6) | 0.6: −2.8, 3: −11.9, 6: −19.9 | Interpolated **4.0 s**, bracket 3–6 s; no break-even in 21 % of resamples |
| l4-express lift rate, m/s (2.2) | 0.7: −17.3, 1.4: −9.0, 2.2: −14.7 | Never overtakes; the differences are within seed noise |
| l4-express climb time, s (4) | 4: −14.7, 9: −19.7, 14: −25.7 | Never overtakes; each extra 5 s costs about 5–6 points |
| low-reef-sprinter top speed, m/s (5.0) | 3.6: −30.2, 4.3: −29.2, 5.0: −29.0 | Flat: speed does not help a robot without L4 |
| low-reef-sprinter CORAL placement, s per piece (0.35) | 0.35: −29.0, 1.5: −35.8, 3.0: −44.8 | Never overtakes |

The seed spread is 21–30 points, so single steps under about 5 points are noise.

## B: partner versatility ([study](study-b-partners.json), [results](results-b.json), 4 seeds)

Lift is the candidate's margin minus the median reference's margin with the same partners. Identical alliances are not symmetric here: the median reference with mid partners averages −6, not 0. The cause was not found, since the seeded starts are point-symmetric as a set. **Bold** marks a resolved lift, where the paired 95 % interval excludes zero.

| Partner set | reef-and-net | l4-express | low-reef-sprinter |
| --- | --- | --- | --- |
| weak (two rookie kit bots, no L4, no climb) | −1.2 | −5.5 | **−42.5** |
| mid (two median cyclers) | **+20.0** | +0.5 | **+11.0** |
| strong (two elite CORAL and ALGAE cyclers) | **−9.0** | +1.8 | +6.8 |
| mixed (one strong, one kit) | **−9.0** | −5.8 | −11.5 |
| same-role (two copies of itself) | **+11.2** | **+11.0** | **−18.0** |
| Mean lift / spread | +0.2 / 29.0 | −2.2 / 7.5 | −9.1 / 53.5 |

- **reef-and-net** is best with median partners and worse when a partner also works the NET (strong, mixed). Three of itself works well.
- **l4-express** is the steadiest: no set moves it outside noise, except as three of a kind.
- **low-reef-sprinter** needs partners that reach L4. With kit partners, nobody scores L4 and it collapses.

## C: CORAL STATION interval ([study](study-c-supply.json), [results](results-c.json), weak partners, 6 seeds)

| Seconds between drops (native 2.5) | reef-and-net | l4-express | low-reef-sprinter |
| --- | --- | --- | --- |
| 2.5 | −18.7 | −23.3 | −61.0 |
| 4 | −15.0 | −22.0 | −60.8 |
| 6 | −0.5 | −13.3 | −49.3 |
| 9 | +2.0 | −17.5 | −49.7 |

reef-and-net stays the leader over the whole range, with no break-even. Its lead grows as CORAL gets scarcer, because ALGAE does not come from the stations.

## Reading

- **reef-and-net** leads study A overall (separated from the runner-up), but the lead comes from the mid-partner context (+13.2 against −6.0). With weak partners it is −18.7 against l4-express's −23.3, not separated in study C, and −1.2 lift over the reference (unresolved). It pulls clearly ahead only with median partners (+20 lift, resolved) or when CORAL is scarce (6–9 s between drops: 13–20 points ahead). Its deciding assumptions: an ALGAE pickup well under 6 s (tied at 3 s), and a NET placement under about 4 s (bracket 3–6 s). It has the widest partner swing (+20 to −9 lift), and only 0.66 kg of mass margin.
- **l4-express** is second and indistinguishable from the median reference in every partner set except three of a kind. It is the most partner-proof and the simplest high-reach robot, and its climb time matters more than its lift rate.
- **low-reef-sprinter** is cheapest and lightest. It is good beside L4-capable partners and very poor without them.

## Limits of this evidence

- Kinematic tier only. Placement and ALGAE removal are timed, not physically simulated.
- Reach (L3 against L4) is a range and cannot be swept, so its value is shown only by comparing the candidates.
- The seeded 2025 cast and scenario needed project repairs: paying targets only, CORAL and ALGAE reach, and a denser graph ([build_scenario.py](../../scripts/build_scenario.py), [build_graph.py](../../scripts/build_graph.py)).
