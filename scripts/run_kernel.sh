#!/usr/bin/env sh
# Run an Agent FRC command with this project's rules runtime and kernel intake shim.
#   scripts/run_kernel.sh <plugin-root>/scripts/concept-rehearsal.mjs match --scenario ...
# FRC_GAME_RUNTIME defaults to a private runtime so parallel projects do not share one pointer.
here="$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))"
export FRC_GAME_RUNTIME="${FRC_GAME_RUNTIME:-$HOME/.agent-frc/game-runtime-2025poc}"
export PYTHONPATH="$here/kernel_shim"
exec node "$@"
