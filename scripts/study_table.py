"""Print a compact summary table from one or more concept-study results JSON files."""
import json
import sys

for path in sys.argv[1:]:
    d = json.load(open(path, encoding="utf-8"))
    print(f"== {path}: status {d['status']}, planned {d.get('plannedMatches')}, leader {d.get('leader')} ({d.get('leaderDecidedBy')})")
    for r in d.get("ranking", []):
        ci = r.get("marginCI95")
        print(
            f"  {r['rank']}. {r['id']:<24} mean {r['meanMargin']:>7} worst {r['worstMargin']:>7} "
            f"CI {ci} margins {r.get('margins')} spread {r.get('seedSpread')}"
        )
    fr = d.get("fragility") or {}
    print("  fragile:", fr.get("fragile"), json.dumps(fr.get("flips"))[:600])
