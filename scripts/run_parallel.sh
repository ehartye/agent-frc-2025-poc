#!/usr/bin/env sh
# Run an Agent FRC command with this project's private rules runtime and the pool shim.
#   scripts/run_parallel.sh <plugin-root>/scripts/concept-tournament.mjs study.json --workers 6 ...
here="$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))"
export FRC_GAME_RUNTIME="${FRC_GAME_RUNTIME:-$HOME/.agent-frc/game-runtime-2025poc}"
export PYTHONPATH="$here/pool_shim"
exec node "$@"
