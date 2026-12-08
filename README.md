# Agent FRC 2025 proof of concept: conceptual design rerun

A fresh run of conceptual design for the 2025 FRC game, REEFSCAPE, on Agent FRC 0.169.0. The earlier design stays on `main` and in Git history.

- [Project workflow](docs/workflow.md): each Agent FRC step and what it produced.
- [Reboot note](docs/reboot-note.md): where this branch came from.
- `kickoff/`: game selection, reference cast, partner sets and match roles.
- `experiments/`: one folder per design question.

## Where things stand

Conceptual design has [three candidates with evidence](experiments/concept-study/README.md) for a provisional CORAL-scorer role ([strategy](kickoff/strategy.md)). No concept is selected. Rehearsals run through `scripts/run_kernel.sh`, which sets a private rules runtime and the project's kernel intake shim.
