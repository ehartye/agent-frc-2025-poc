# Concept of operations: 2025 REEFSCAPE

Provisional ConOps for the role in [`strategy.md`](strategy.md); full candidate specs, 3D opportunity studies, and comparative sweeps live in [`conceptual-design.md`](conceptual-design.md).

## Mission

Score `CORAL` on our `REEF` (`L1–L4`) from the `CORAL STATION` chutes for the full match, extract `REEF` `ALGAE` for the `NET` or `PROCESSOR` when `CORAL` runs short or partners saturate the `REEF`, and finish latched to a `BARGE` `CAGE`.

## Match timeline (`156 s` simulation)

| Period | What the robot does | Evidence |
| --- | --- | --- |
| `AUTO` (`0–15 s`) | Cross starting line (`award.leave`, `3 pts`), score preload on `L4` (`7 pts`, `L3` `6 pts` on `low-reef-sprinter`), and cycle nearby marks/`REEF` `ALGAE`. | `award.leave` and `AUTO` `CORAL`/`NET` awards verified across all 5 `physics3d` studies ([`solo-evaluation.md`](solo-evaluation.md)). |
| `TELEOP` (`18–153 s`) | Cycle `CORAL STATION` chutes (`29` drops per station every `2.1 s`, aligned human racks `minInwardFacingDot >= 0.833`) to open `REEF` branches (`L1–L4`, `maxPieces: 1`), pull `REEF` `ALGAE` (`1.05 m` / `1.35 m`) into `NET` or `PROCESSOR`, and fall back to legal `defend_zone` shadow patrol if all stock/stations are exhausted or claimed. | Verified in [`coral-station-routes.json`](results/coral-station-routes.json), [`reef-levels-coral-rp.json`](results/reef-levels-coral-rp.json), and [`algae-net-vs-processor.json`](results/algae-net-vs-processor.json). |
| `END GAME` (last `~16–18 s`) | Drive to an open `BARGE` `CAGE` (`0.689 m` `DEEP CAGE` or `1.375 m` `SHALLOW CAGE` under the `1.602 m` `NET`) and hoist before match end. | Verified in [`barge-climb-levels.json`](results/barge-climb-levels.json) and `28` packed 3D replays. |

## Operating conditions & what would overturn this

- **Field:** native 2025 field and stock ([`scenario/reefscape.json`](scenario/reefscape.json)).
- **Partners:** evaluated across rookie `weak`, `mid`, `strong`, `mixed`, and `same-role` pairings ([`results/partners.json`](results/partners.json)).
- **What would overturn the `#1 reef-and-net` lead:** if physical prototyping shows `ALGAE` intake slows past `~3–4 s/piece` with weak partners ([`results/break-even.json`](results/break-even.json)) or cannot stay under the `52.16 kg` (`limit.r103`) mass limit, `l4-express` (`1.16 kg` margin, `+19.19` partner-versatility mean) is the fallback.
