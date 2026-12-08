#!/usr/bin/env sh
# Rebuild the local conceptual design showcase in docs/showcase (not published).
#   scripts/build_showcase.sh <plugin-root>
# Replays are the study's own matches (same scenario, partners and seed). Serve with:
#   node scripts/serve_showcase.mjs 8025
set -e
P="$1"; R=docs/showcase/replays; S=kickoff/scenario/reefscape.json
cd "$(dirname "$0")/.."
replay() { # id concept behavior partners seed caption
  rm -rf "$R/$1"
  scripts/run_kernel.sh "$P/scripts/concept-rehearsal.mjs" match --scenario "$S" --mode kinematic --seed "$5" \
    --swap-bot "B1=kickoff/concepts/$2.json" --swap-behavior "B1=kickoff/cast/behaviors/$3.json" \
    --ecosystem "kickoff/cast/partners/$4.json" --season-label "REEFSCAPE 2025 (kernel 8bd82df + project intake shim)" \
    --caption "$6" --pack-viewer "$R/$1" > /dev/null
}
replay sprinter-mid low-reef-sprinter reef-cycler mid 1 "Low-reef sprinter (B1) with two mid CORAL partners: the study's headline context. Seed 1. Kinematic tier; CAGE points are not paid in rehearsal." &
replay sprinter-weak low-reef-sprinter reef-cycler weak 1 "Low-reef sprinter (B1) with two kit partners: its failure case. No blue robot reaches L4, so it is no better than a mid robot. Seed 1." &
replay allrounder-weak all-rounder reef-and-algae weak 1 "CORAL and ALGAE all-rounder (B1) with two kit partners: its best lift over a mid robot (+26). Seed 1." &
replay allrounder-algae all-rounder reef-and-algae algae-partner 3 "All-rounder (B1) beside an ALGAE specialist: its worst partner set, two robots chasing 9 ALGAE. Seed 3 (lost by 17; the set's mean was -12, seed 1 won by 21)." &
replay l4-same l4-express reef-cycler same-role 1 "Three L4 expresses (B1 and two copies): its best lift over a mid robot (+43). Seed 1." &
wait
mkdir -p docs/showcase/studies
cp experiments/concept-study/results-*.html docs/showcase/studies/
rm -rf docs/showcase/results
node "$P/scripts/robot-highlights.mjs" highlights.json docs/showcase/results
