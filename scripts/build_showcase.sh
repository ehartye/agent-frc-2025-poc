#!/usr/bin/env sh
# Build the rerun-3 conceptual design showcase in artifacts/showcase (Git-ignored; replays are ~20 MB each).
#   FRC_GAME_RUNTIME=<runtime> scripts/build_showcase.sh <agent-frc plugin root>
# Packs three replays per candidate, re-played from the study trials named in each --why, then
# builds the candidate-pool page with the three study pages.
set -eu
P="$1"
OUT=artifacts/showcase
REPLAYS="$OUT/replays"
rm -rf "$OUT"
mkdir -p "$REPLAYS"
SCEN=kickoff/scenario/reefscape.json
first=1

pack() { # id concept seed partner-set-or-mid title why
  eco=""
  [ "$4" != mid ] && eco="--ecosystem kickoff/cast/partners/$4.json"
  app=""
  [ "$first" = 1 ] || app="--append"
  first=0
  # shellcheck disable=SC2086
  node "$P/scripts/concept-rehearsal.mjs" match --scenario "$SCEN" --swap-bot "B1=kickoff/concepts/$2.json" \
    $eco --seed "$3" --pack-viewer "$REPLAYS" $app --run-id "$1" --run-title "$5" --why "$6" > "artifacts/showcase-$1.log" 2>&1
  python -c "import json,sys;s=open(sys.argv[1],encoding='utf-8').read();d=json.loads(s[s.index('{'):s.rindex('}')+1])['summary'];print(sys.argv[2],d['blueMatchPoints'],d['redMatchPoints'])" "artifacts/showcase-$1.log" "$1"
}

pack rn-mid-s3 reef-and-net 3 mid "Reef and Net, median partners, seed 3" "Best seed in its strongest context: study A regional-mid, 269-243 (lift +20 over the median reference in study B)."
pack rn-weak-s4 reef-and-net 4 weak "Reef and Net, rookie kit partners, seed 4" "Best seed with weak partners: study A regional-weak-partners, 235-243; not separated from L4 Express there."
pack rn-strong-s4 reef-and-net 4 strong "Reef and Net, strong ALGAE partners, seed 4" "Its weak spot: study B strong partners, median seed 251-249 (lift -9, resolved); partners also work the NET."
pack l4-mid-s3 l4-express 3 mid "L4 Express, median partners, seed 3" "Best seed: study A regional-mid, 255-247; indistinguishable from the median reference."
pack l4-weak-s4 l4-express 4 weak "L4 Express, rookie kit partners, seed 4" "Best seed with weak partners: study A regional-weak-partners, 229-239."
pack l4-strong-s4 l4-express 4 strong "L4 Express, strong partners, seed 4" "Best partner-study match: study B strong partners, 256-233; the steadiest candidate across partner sets."
pack sp-mid-s3 low-reef-sprinter 3 mid "Low Reef Sprinter, median partners, seed 3" "Best seed: study A regional-mid, 259-245; partners reach L4 (lift +11, resolved)."
pack sp-strong-s4 low-reef-sprinter 4 strong "Low Reef Sprinter, strong partners, seed 4" "Best partner-study match: study B strong partners, 263-241."
pack sp-weak-s3 low-reef-sprinter 3 weak "Low Reef Sprinter, rookie kit partners, seed 3" "Its weak spot: study A regional-weak-partners best seed is still 191-243 (lift -42.5, resolved): nobody reaches L4."

S=experiments/concept-study
# Workaround: each packed run lists every robot in the match as a candidate, so the pool page shows the
# seeded partners and opponents as candidates. Keep only the focal concept (slot B1).
python scripts/prune_showcase_manifest.py "$REPLAYS/manifest.json"
# Rank from study A only: the pool merges every --study ranking, mixing study B's reference into the
# ranks with numbers from another study. Studies B and C stay linked as pages.
node "$P/scripts/concept-showcase.mjs" --replays "$REPLAYS" --out "$OUT" \
  --study "$S/results-a.json" \
  --study-page "$S/results-a.html" --study-page "$S/results-b.html" --study-page "$S/results-c.html" \
  --title "REEFSCAPE 2025 conceptual design candidates (rerun 3, Agent FRC 0.175.0)"
