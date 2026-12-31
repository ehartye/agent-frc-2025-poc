# Preliminary Design Handoff: Reef and Net

- **Handoff ID:** `ph-1-0-4675189be8`
- **Mode:** `promoted`
- **Preliminary Release:** `1.0`
- **Issue:** `reef-and-net-1.0`
- **Gate Verdict:** `layout-checked`
- **Upstream Concept Handoff:** `ch-reef-and-net-638adbd15d`

## Envelope & Datums (mm)
- pose: stowed
- posesChecked: stowed,intake_deployed,l4_scoring,net_scoring,climb_deployed
- stowedHeightMm: 610
- maxHeightMm: 2317.733
- frameLengthMm: 700
- frameWidthMm: 700
- bumperLengthMm: 860
- bumperWidthMm: 860
- maxReachMm: 239.999
- stowedBoundsMm: -430,-430,0,430,430,610
- maxBoundsMm: -430,-430,0,589.999,430,2317.733

## Motion Contract
- Motions (9): acquire, retain, transfer, deliver_l4, deliver_net, reset, endgame_climb, park, service_carriage
- Mission Cases: 2
- Displaced Control: bumper_front vs intake_arm_l during acquire

## Bench Tests
- **algae-reef-pull-and-net-bench**: Consecutive REEF ALGAE extraction and BARGE NET release success rate on full-height mock-up (pass 0.9, fail 0.7 ratio)
- **deep-cage-climb-latch-bench**: Time to lift 51.5 kg chassis clear of floor while maintaining V_bus >= 9.0 V (pass 3.5, fail 5.5 s)

## First Work Items
- **Plan and run bench test: algae-reef-pull-and-net-bench**: Consecutive REEF ALGAE extraction and BARGE NET release success rate on full-height mock-up (pass 0.9, fail 0.7 ratio)
- **Plan and run bench test: deep-cage-climb-latch-bench**: Time to lift 51.5 kg chassis clear of floor while maintaining V_bus >= 9.0 V (pass 3.5, fail 5.5 s)
