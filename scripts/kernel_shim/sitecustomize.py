"""Project shim for frc-design-kernel 8bd82df: make the kinematic intake respect piece kind and height.

Loaded only when this folder is on PYTHONPATH (scripts/run_kernel.sh sets it). The installed
runtime is not modified. Every result produced with it is labelled "kernel 8bd82df + intake shim".

Why: `concept_kinematic._step_intake` takes any piece within reach whose z is at most 0.30 m,
whatever the robot's input ports say. A CORAL-only robot passing a staged mark picks up the
ALGAE stacked on it, can never score it, and stops for the rest of the match. No input can
take a REEF ALGAE (0.91 or 1.31 m), whatever its `acquireHeight`. Filed in the project wiki as
`frc-design-kernel-concept-intake-ignores-kind-and-height`.

What it changes, and nothing else:
1. A robot takes only piece kinds that one of its scoring targets accepts through a compatible
   output (the same set the kernel's own AI uses to choose stock).
2. It holds at most one piece of each kind (G407: at most 1 CORAL and 1 ALGAE).
3. A piece is taken only when its true height lies within an input's `acquireHeight` band
   (+/- 0.10 m). An input whose id starts with a piece name ("coral-in", "algae-in") takes only
   that piece. REEF ALGAE are staged at 0.25 m so the kernel's AI can see them (it ignores
   stock above 0.30 m); their true heights come from their ids: "reef-algae-<side>-<face>",
   odd faces 0.91 m, even faces 1.31 m (project premise `reefAlgaeHeightsM`).
"""

from __future__ import annotations

import re
from math import hypot

_REEF_ALGAE = re.compile(r"^reef-algae-(blue|red)-(\d+)$")
_REEF_ALGAE_Z = (0.91, 1.31)


def _true_z(piece_id: str, z: float) -> float:
    m = _REEF_ALGAE.match(piece_id)
    if m:
        return _REEF_ALGAE_Z[(int(m.group(2)) - 1) % 2]
    return z


def _install() -> None:
    try:
        from frc_design_kernel.trials import concept_kinematic as ck
        from frc_design_kernel.trials.ai_observation import _compatible_output
    except Exception:  # not the game runtime: do nothing
        return

    def _allowed_kinds(entry, scenario):
        return {pk for tgt in scenario.alliance_scoring_targets(entry.alliance)
                if _compatible_output(entry, tgt) is not None for pk in tgt.piece_kinds}

    def _step_intake(entry, scenario, st, dec, all_held, t, dt, enabled, in_band):
        rid, spec, pos = entry.id, entry.spec, st["pos"][entry.id]
        if not (enabled and dec.action in ("collect", "drive_to_stock") and not in_band and len(st["held"][rid]) < spec.capacity):
            st["intake_dwell"][rid] = 0.0
            return
        eff_in_s = scenario.rate_limits.effective_intake_s(spec.intake.seconds_per_piece)[0] if scenario.rate_limits else spec.intake.seconds_per_piece
        reach = spec.frame_x_m / 2.0 + max(i.extension_m for i in spec.inputs) + 0.36
        allowed = _allowed_kinds(entry, scenario)
        held_kinds = {st["all_stock"][i].kind for i in st["held"][rid]}

        def takes(idx):
            seed = st["all_stock"][idx]
            if (allowed and seed.kind not in allowed) or seed.kind in held_kinds:
                return False
            z = _true_z(seed.piece_id, st["stock_pos"][idx][2])
            name = seed.kind.split(".")[-1]
            for inp in spec.inputs:
                prefix = inp.id.split("-")[0]
                if prefix in ("coral", "algae") and prefix != name:
                    continue
                if inp.acquire_min_m - 0.10 <= z <= inp.acquire_max_m + 0.10:
                    return True
            return False

        nearby = sorted(
            (hypot(st["stock_pos"][idx][0] - pos[0], st["stock_pos"][idx][1] - pos[1]), idx)
            for idx in range(len(st["all_stock"]))
            if idx not in all_held and idx not in st["in_flight"] and idx not in st["inactive_stock"]
            and st["stock_pos"][idx][2] <= 0.30 and takes(idx)
        )
        nearby = [pair for pair in nearby if pair[0] <= reach]
        if not nearby:
            st["intake_dwell"][rid] = 0.0
            return
        st["intake_dwell"][rid] += dt
        for _, idx in nearby:
            kind = st["all_stock"][idx].kind
            if len(st["held"][rid]) >= spec.capacity or kind in held_kinds or st["intake_dwell"][rid] + 1e-9 < eff_in_s:
                break
            st["intake_dwell"][rid] -= eff_in_s
            st["held"][rid].append(idx)
            held_kinds.add(kind)
            all_held.add(idx)
            st["held_since"][idx] = t
            st["captured"][rid].append({"t": round(t, 4), "robot": rid, "piece": st["all_stock"][idx].piece_id})

    ck._step_intake = _step_intake

    # 4. "preload": "season" gives every robot the season preload (1 CORAL) whatever its ports
    #    (scripts/concept_rehearsal.py). A robot with no output for that kind would hold it all
    #    match. Such a robot starts empty and the preload piece is removed.
    from dataclasses import replace

    orig_run = ck.run_kinematic_concept_match

    def run_kinematic_concept_match(season, field, scenario, *args, **kwargs):
        kinds = {s.piece_id: s.kind for s in scenario.stock}
        drop, robots = set(), []
        for r in scenario.robots:
            allowed = _allowed_kinds(r, scenario)
            bad = {p for p in r.preload_ids if allowed and kinds.get(p) not in allowed}
            if bad:
                drop |= bad
                r = replace(r, preload_ids=tuple(p for p in r.preload_ids if p not in bad))
            robots.append(r)
        if drop:
            scenario = replace(scenario, robots=tuple(robots),
                               stock=tuple(s for s in scenario.stock if s.piece_id not in drop))
        return orig_run(season, field, scenario, *args, **kwargs)

    ck.run_kinematic_concept_match = run_kinematic_concept_match


_install()
