# Agent FRC 2025 proof of concept: conceptual design rerun 3

Conceptual design for the 2025 FRC game, REEFSCAPE, rerun from a blank branch on Agent FRC 0.175.0. Earlier reruns stay in Git history.

- [Project workflow](docs/workflow.md): each Agent FRC step and what it produced.
- [Reboot note](docs/reboot-note.md): where this branch came from.
- [Strategy](kickoff/strategy.md) and [concept of operations](kickoff/conops.md): the provisional role.
- [Concept study](experiments/concept-study/README.md): three candidates with break-evens and partner versatility.

Regenerate with `python scripts/build_scenario.py --graph dense`, then the prepared runtime's Python on `scripts/build_graph.py`, then `python scripts/build_concepts.py` and `python scripts/build_studies.py`. Run a study with `node <plugin>/scripts/concept-tournament.mjs <study> --out <results> --workers 6`.
