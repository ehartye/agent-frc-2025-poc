# Agent FRC 2025 proof of concept: conceptual design rerun

Conceptual design for the 2025 FRC game, REEFSCAPE, rerun from a blank branch on Agent FRC 0.174.0. The earlier design stays on `main` and in Git history.

- [Project workflow](docs/workflow.md): each Agent FRC step and what it produced.
- [Reboot note](docs/reboot-note.md): where this branch came from.
- [Strategy](kickoff/strategy.md) and [concept of operations](kickoff/conops.md): the provisional role.
- [Concept study](experiments/concept-study/README.md): three candidates with break-evens and partner versatility.

Regenerate the scenario and repaired cast with the prepared runtime's Python (`scripts/extend_scenario.py`), the concepts with `scripts/build_concepts.py`, and the studies with `scripts/build_studies.py`. Run a study in parallel with `scripts/run_parallel.sh <plugin>/scripts/concept-tournament.mjs <study> --out <results> --workers 6`.
