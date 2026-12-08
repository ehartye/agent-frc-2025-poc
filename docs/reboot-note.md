# Reboot note

The owner ordered a second blank-branch rerun of conceptual design on 2026-12-08.

- **Source:** `main` at `0136cabd40a61b44f75daabd8ad8b2716817b337` (PR #191).
- **Branch:** `conceptual-design-reboot`. The first rerun, on Agent FRC 0.169.0, ends at `9c5dc4b`; commit `b3667cb` cleared every file except `.git`.
- **Why:** Agent FRC 0.170.0 to 0.174.0 shipped fixes for most of the faults the first rerun reported (CAGE scoring, intake kind and height, season supplies, lift rate, match speed, scenario generation, break-even brackets, replays in the showcase). The rerun starts again from the tools as released.
- **Tooling:** Agent FRC 0.174.0 (`256b127`), rules runtime frc-design-kernel `bb374cc` (game model 33, answers 3) with the 2025 season pack, in a private runtime root set by `FRC_GAME_RUNTIME`.
- **Outgoing lessons:** the earlier design is on `main`; the first rerun's evidence is in Git history at `9c5dc4b`; the project wiki's 2025 reboot note (project `frc/2025-poc`) records both.

No `iterations/` folder is created; Git history is the archive.
