"""Keep only the focal concept (slot B1) in each packed run's candidate list.

concept-rehearsal --pack-viewer lists every robot in a match as a run candidate, so
concept:showcase shows seeded partners and opponents as design candidates.
    python scripts/prune_showcase_manifest.py artifacts/showcase/replays/manifest.json
"""

import json
import sys

path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    manifest = json.load(f)
for run in manifest["runs"]:
    run["candidates"] = [c for c in run["candidates"] if "B1" in c.get("slots", [])]
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps(manifest, indent=2) + "\n")
