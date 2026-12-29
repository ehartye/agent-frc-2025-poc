# Strategy: 2025 REEFSCAPE (provisional)

The owner has not chosen a final concept yet; this page summarizes the refreshed `2025` conceptual design evidence on kernel `2418630d644f0159671d6830879f1d8c727abe6e`.

## Rules and field basis

- Season pack `2025`, kernel `2418630d644f0159671d6830879f1d8c727abe6e`.
- Native 2025 field and supplies ([`scenario/reefscape.json`](scenario/reefscape.json)): `6` `CORAL` and `6` `ALGAE` field marks, `12` `REEF` `ALGAE` (`1.05 m` and `1.35 m`), `2` `CORAL STATION` chutes per alliance (`29` drops every `2.1 s` with aligned off-field human racks), `1` `CORAL` preload per robot, paying `REEF` `L1–L4` (`branch` `maxPieces: 1`), `NET`, `PROCESSOR`, and `DEEP`/`SHALLOW` `CAGE`s.
- The project scenario preserves paying targets (`39` BLUE targets), repairs `median-cycler` (`1.90 m` `CORAL` release) and `strong-cycler` (`2.30 m` `ALGAE` release), and compiles a `105`-node, `955`-edge obstacle-cleared corridor graph ([`scripts/build_graph.py`](../scripts/build_graph.py)) validated for `0.62 m` stowed and `1.40 m` extended envelopes.

## Role discovery

`meta:discover` over the five seeded alliances ([`experiments/meta/meta-discover.md`](../experiments/meta/meta-discover.md), `2` seeds, `50` matches):

| Alliance | Mean margin | Nash weight | Reading |
| --- | --- | --- | --- |
| `baseline-cyclers` | +21.5 | 50 % | Three independent scorers |
| `split-lane-offense` | +21.5 | 50 % | Same as baseline |
| `feeder-synergy` | +13.2 | 0 % | No ferry target in 2025 |
| `choke-control` | −24.5 | 0 % | Corridor warden gives up scorer points |
| `pin-pressure` | −31.8 | 0 % | Pin defender costs more than it denies |

Independent scoring is the only role with Nash weight.

## Provisional role

**An independent `REEF` scorer that adds `REEF` `ALGAE` (`NET`/`PROCESSOR`) when `CORAL` saturates and climbs a `BARGE` `CAGE`.** Across the 9 refreshed studies ([`conceptual-design.md`](conceptual-design.md)), `reef-and-net` leads `ranking` (`+20.83`, `95% CI [+10.22, +31.44]`, `4.00` RP), `partners` (`+33.38`, `4.75` RP), and `supply` (`+25.25` base, staying positive down to `9.0 s` drops).

Concept of operations: [`conops.md`](conops.md). Full 3D & comparative results: [`conceptual-design.md`](conceptual-design.md) and [`solo-evaluation.md`](solo-evaluation.md).
