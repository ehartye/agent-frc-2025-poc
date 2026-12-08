"""Write the project's 2025 reference cast: bots, behaviors, alliances and partner sets.

The 0.169.0 seed cast cannot play 2025 (its cyclers shoot CORAL, no bot handles ALGAE,
its behaviors omit the area every native 2025 piece sits in, and its partner sets also
replace the opponents). This script writes a replacement under kickoff/cast/.

Rates are calibrated to public 2025 evidence summarised in the project wiki's 2025
compendium: elite CORAL cycles "as short as 5 seconds" (1771), an elite alliance filling
every L2-L4 branch with about 20 s left (ISR 3 M1 breakdown), a record alliance score of
249 (Waterloo); a regional mid robot is taken as about 8 CORAL a match. The kinematic
engine has no alignment, driver error or traffic loss beyond its traffic model, so the
placement and intake times below absorb them. Every number is labelled `assumed`.

Run with any Python 3.14: python scripts/build_cast.py
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAST = ROOT / "kickoff" / "cast"


def q(v, unit, basis, label="assumed"):
    return {"value": v, "unit": unit, "label": label, "basis": basis}


def rng(lo, hi, unit, basis, label="assumed"):
    return {"min": lo, "max": hi, "unit": unit, "label": label, "basis": basis}


MASS = rng(43.0, 49.5, "kg", "82-95% of the 52.16 kg R103 robot mass limit (seeded basis, limit.r103)")


def body(max_h, reach=0.3, stowed=0.95):
    return {
        "frameLength": q(27.0, "in", "Typical 2025 reef robot frame"),
        "frameWidth": q(27.0, "in", "Typical 2025 reef robot frame"),
        "bumper": q(3.25, "in", "R402 bumper depth with cover"),
        "stowedHeight": q(stowed, "m", "Within the 42 in starting height (R104)"),
        "maxHeight": q(max_h, "m", "Elevator extended to its highest scoring target"),
        "maxReach": q(reach, "m", "Within the 18 in extension limit (R105)"),
    }


def drive(top, accel, rot=360.0, basis="Reference swerve"):
    return {"type": "swerve", "topSpeed": q(top, "m/s", basis), "accel": q(accel, "m/s2", basis),
            "rotation": q(rot, "deg/s", basis)}


def coral_in(sec):
    return {"id": "coral-in", "face": "front", "pieces": ["coral"], "width": q(0.5, "m", "Funnel mouth"),
            "extension": q(0.0, "m", "Station-fed funnel inside the frame"),
            "headingTolerance": q(35.0, "deg", "Funnel capture cone"),
            "secondsPerPiece": q(sec, "s", "Station hand-off and settle, per 2025 cycle evidence"),
            "requiresStop": True, "acquireHeight": rng(0.0, 0.3, "m", "Station drop and marks on the carpet")}


def algae_in(sec, lo=0.2, hi=1.4):
    return {"id": "algae-in", "face": "front", "pieces": ["algae"], "width": q(0.45, "m", "Algae roller"),
            "extension": q(0.2, "m", "Roller reaches past the bumper"),
            "headingTolerance": q(25.0, "deg", "Roller capture cone"),
            "secondsPerPiece": q(sec, "s", "Pull ALGAE off the REEF or a mark"),
            "requiresStop": True, "acquireHeight": rng(lo, hi, "m", "Marks (0.26 m) up to the L3-L4 REEF gap (1.31 m)")}


def coral_place(sec, succ, lo, hi):
    return {"id": "coral-out", "face": "front", "kind": "place", "pieces": ["coral"],
            "secondsPerPiece": q(sec, "s", "Align, raise, place and stow (height-independent in 0.169.0)"),
            "requiresStop": True, "successFraction": q(succ, "1", "Placement reliability"),
            "place": {"standOff": rng(0.0, 0.15, "m", "Bumper to the REEF face"),
                      "headingTolerance": q(8.0, "deg", "Branch alignment"),
                      "releaseHeight": rng(lo, hi, "m", "Lowest to highest reachable target centre")}}


def net_place(sec, succ):
    return {"id": "net-out", "face": "front", "kind": "place", "pieces": ["algae"],
            "secondsPerPiece": q(sec, "s", "Raise and throw ALGAE over the NET"),
            "requiresStop": True, "successFraction": q(succ, "1", "NET reliability"),
            "place": {"standOff": rng(0.2, 0.6, "m", "Bumper to the BARGE"),
                      "headingTolerance": q(15.0, "deg", "NET alignment"),
                      "releaseHeight": rng(1.85, 2.1, "m", "Above the NET (1.6-2.26 m)")}}


def processor_out(sec, succ):
    return {"id": "processor-out", "face": "front", "kind": "ranged", "pieces": ["algae"],
            "secondsPerPiece": q(sec, "s", "Eject ALGAE into the PROCESSOR"), "requiresStop": True,
            "successFraction": q(succ, "1", "PROCESSOR reliability"),
            "ranged": {"releaseHeight": q(0.45, "m", "Roller height"), "launchSpeed": rng(1.0, 6.0, "m/s", "Eject speed"),
                       "elevation": rng(-10.0, 40.0, "deg", "Eject angle"), "elevationSlew": q(90.0, "deg/s", "Fixed eject"),
                       "aimTolerance": q(8.0, "deg", "PROCESSOR opening width")}}


def bot(bid, name, basis, max_h, drv, inputs, outputs, cap):
    return {"schema": "frc-design-kernel/concept@1", "id": bid, "name": name, "basis": basis, "body": body(max_h),
            "mass": MASS, "drive": drv, "inputs": inputs,
            "storage": {"capacity": {k: q(v, "pieces", "G407: control at most 1 CORAL and 1 ALGAE") for k, v in cap.items()},
                        "transferTime": q(0.1, "s", "Direct hand-off")},
            "outputs": outputs, "concurrency": {"intakeWhileScoring": False}}


BOTS = {
    "kit-reef": bot("kit-reef", "Kit reference (L1-L3)",
                    "KitBot-class placer: no L4, slow cycles (about 20 s, about 5 CORAL a match).", 1.35,
                    drive(3.2, 2.5, 270, "Kit swerve, conservative tuning"),
                    [coral_in(3.5)], [coral_place(8.0, 0.85, 0.3, 1.25)], {"coral": 1}),
    "mid-reef": bot("mid-reef", "Mid reference (L1-L4 CORAL)",
                    "Typical regional CORAL cycler: all four levels, about 15 s cycles (about 8 CORAL a match), no ALGAE.", 2.0,
                    drive(3.8, 3.0, 360, "Regional swerve"),
                    [coral_in(2.5)], [coral_place(6.0, 0.9, 0.3, 1.85)], {"coral": 1}),
    "strong-reef": bot("strong-reef", "Strong reference (CORAL + ALGAE)",
                       "Elite all-rounder: about 6 s CORAL cycles (about 20 CORAL a match), ALGAE to the NET.", 2.1,
                       drive(4.6, 6.0, 540, "Elite swerve with automation"),
                       [coral_in(0.8), algae_in(1.0)], [coral_place(2.0, 0.96, 0.3, 1.85), net_place(1.5, 0.92)],
                       {"coral": 1, "algae": 1}),
    "algae-spec": bot("algae-spec", "ALGAE specialist",
                      "Partner that clears REEF ALGAE into the PROCESSOR or NET and handles no CORAL.", 2.1,
                      drive(4.0, 3.5, 360, "Regional swerve"),
                      [algae_in(1.2)], [net_place(2.0, 0.85), processor_out(1.0, 0.95)], {"algae": 1}),
}

# confirm_s must exceed every intake secondsPerPiece, or acquisition times out every time (kernel 8bd82df).
ARBITER = {"decision_interval_s": 0.25, "commitment_s": 0.45, "confirm_s": 4.0, "recovery_s": 1.0, "cooldown_s": 1.5}
BEHAVIORS = {
    "reef-cycler": {"format": 1, "label": "Reef cycler", "arbiter": ARBITER,
                    "behaviors": [{"module": "score_target", "priority": 3.0, "params": {"min_batch": 1, "when_closed": "stage"}},
                                  {"module": "collect_stock", "priority": 2.0, "params": {"fill_target": 1}}],
                    "stock_selector": {"module": "nearest", "areas": {
                        "zone.alliance-side-beyond-barge": {"priority": 2.0, "max_route_m": 14.0}}}},
    "reef-and-algae": {"format": 1, "label": "Reef cycler that also clears ALGAE", "arbiter": ARBITER,
                       "behaviors": [{"module": "score_target", "priority": 3.0, "params": {"min_batch": 1, "when_closed": "stage"}},
                                     {"module": "collect_stock", "priority": 2.0, "params": {"fill_target": 1}}],
                       "stock_selector": {"module": "nearest", "areas": {
                           "zone.alliance-side-beyond-barge": {"priority": 2.0, "max_route_m": 14.0},
                           "zone.reef-zone": {"priority": 2.0, "max_route_m": 14.0}}}},
    "algae-cycler": {"format": 1, "label": "ALGAE cycler", "arbiter": ARBITER,
                     "behaviors": [{"module": "score_target", "priority": 3.0, "params": {"min_batch": 1, "when_closed": "stage"}},
                                   {"module": "collect_stock", "priority": 2.0, "params": {"fill_target": 1}}],
                     "stock_selector": {"module": "nearest", "areas": {
                         "zone.reef-zone": {"priority": 3.0, "max_route_m": 14.0},
                         "zone.alliance-side-beyond-barge": {"priority": 1.0, "max_route_m": 14.0}}}},
    "corridor-warden": json.loads((ROOT / "kickoff/seeded-cast/behaviors/corridor-warden.json").read_text()),
}


def member(slot, b, beh, drv="veteran"):
    return {"slot": slot, "bot": f"../bots/{b}.json", "behavior": f"../behaviors/{beh}.json", "driver": drv}


def bb(b):
    """Behavior for a bot when it plays an offensive role."""
    return {"strong-reef": "reef-and-algae", "algae-spec": "algae-cycler"}.get(b, "reef-cycler")


ALLIANCES = {
    "three-coral": ("Three CORAL cyclers", ["mid-reef", "mid-reef", "mid-reef"], None),
    "coral-plus-algae": ("Two CORAL cyclers and an ALGAE specialist", ["mid-reef", "mid-reef", "algae-spec"], None),
    "regional-mix": ("Strong captain, mid and kit partners", ["strong-reef", "mid-reef", "kit-reef"], None),
    "coral-plus-defense": ("Two CORAL cyclers and a corridor defender", ["mid-reef", "mid-reef", "mid-reef"], 3),
}

# Partner sets replace only B2 and B3; the opponents stay the scenario's (three mid cyclers).
PARTNERS = {
    "weak": ("Two kit partners, rookie drivers", [("kit-reef", "rookie"), ("kit-reef", "rookie")]),
    "mid": ("Two mid CORAL cyclers", [("mid-reef", "veteran"), ("mid-reef", "veteran")]),
    "strong": ("Two strong all-rounders, elite drivers", [("strong-reef", "elite"), ("strong-reef", "elite")]),
    "mixed": ("One strong, one kit", [("strong-reef", "elite"), ("kit-reef", "rookie")]),
    "algae-partner": ("A mid CORAL cycler and an ALGAE specialist", [("mid-reef", "veteran"), ("algae-spec", "veteran")]),
}


def write(path: Path, doc):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(doc, indent=1) + "\n").encode())


def main():
    for k, d in BOTS.items():
        write(CAST / "bots" / f"{k}.json", d)
    for k, d in BEHAVIORS.items():
        write(CAST / "behaviors" / f"{k}.json", d)
    for k, (name, bots, defender_slot) in ALLIANCES.items():
        members = [member(i + 1, b, "corridor-warden" if defender_slot == i + 1 else bb(b)) for i, b in enumerate(bots)]
        write(CAST / "alliances" / f"{k}.json", {"schema": "agent-frc/concept-alliance@1", "id": k, "name": name,
                                                 "authors": ["2025 rerun"], "basis": name, "members": members})
    for k, (name, mates) in PARTNERS.items():
        slots = {f"B{i + 2}": {"bot": f"../bots/{b}.json", "behavior": f"../behaviors/{bb(b)}.json", "driver": drv}
                 for i, (b, drv) in enumerate(mates)}
        write(CAST / "partners" / f"{k}.json", {"schema": "agent-frc/concept-ecosystem@1", "id": k, "name": name,
                                                "basis": f"{name}; opponents unchanged (three mid CORAL cyclers).", "slots": slots})
    write(CAST / "partners" / "same-role.json", {"schema": "agent-frc/concept-ecosystem@1", "id": "same-role",
                                                 "name": "Two copies of the focal concept", "basis": "Role overlap: B2 and B3 play the focal concept and behavior.",
                                                 "sameAsFocal": True, "driver": "veteran", "slots": {}})
    print("cast written")


if __name__ == "__main__":
    main()
