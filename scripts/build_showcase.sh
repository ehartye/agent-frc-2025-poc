#!/usr/bin/env bash
# Regenerate 2025 project scenarios, corridor graph, concepts, behaviors, and study inputs,
# and run kernel-level corridor-graph validation checks.
# External study execution, 3D replay packing, and showcase HTML generation are invoked by
# the coding agent outside this repository (project files never invoke plugin scripts or
# reference plugin paths or environment variables).
set -euo pipefail
PY="${PYTHON:-python}"

"$PY" scripts/build_scenario.py
"$PY" scripts/build_graph.py
"$PY" scripts/build_concepts.py
"$PY" scripts/build_studies.py

"$PY" - <<'PY'
import json
from pathlib import Path
from frc_design_kernel.trials.corridor_compiler import validate_corridor_graph
from frc_design_kernel.trials.corridor_nav import BotEnvelope, load_corridor_graph

for name in ("kickoff/scenario/corridor-graph.json", "kickoff/seeded-cast/corridor-graph.json"):
    g = load_corridor_graph(json.loads(Path(name).read_text(encoding="utf-8")))
    for label, h in (("stowed-0.62m", 0.62), ("extended-1.40m", 1.40)):
        rep = validate_corridor_graph(g, BotEnvelope(0.86, h, 0.05, 25.0, 4.5), margin_m=0.02)
        assert rep.valid, (
            f"{name} ({label}) invalid: disconnected={rep.disconnected_nodes} "
            f"blocked={rep.blocked_edges} ramp={rep.ramp_issues}"
        )
print("corridor-graph validation passed for both 2025 scenario and seeded-cast")
PY
