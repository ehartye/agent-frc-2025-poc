# Reboot note

The owner ordered a blank-branch rerun of conceptual design on 2026-12-07.

- **Source:** `main` at `0136cabd40a61b44f75daabd8ad8b2716817b337` (PR #191).
- **Branch:** `conceptual-design-reboot`. Its two earlier reboot commits (`6913d28` setup on Agent FRC 0.162.0, `4504f62` the 0.165.0 seed cast) stay in history. Commit `2c765f9` cleared every file except `.git`.
- **Why:** Agent FRC 0.167.0 to 0.169.0 added coral placement, 2025 scoring openings, L4 supports, partner sets and break-even intervals. The earlier run paused because those were missing.
- **Tooling:** Agent FRC 0.169.0 (`3040791`), rules runtime frc-design-kernel `8bd82df` (game model 33, answers 3) with the 2025 season pack.
- **Outgoing lessons:** the earlier design, kickoff, CAD and showcase are on `main` (`kickoff/`, `cad/`, `docs/`). The project wiki holds the 2025 reboot note and the earlier design pages, under project `frc/2025-poc`.

No `iterations/` folder is created; Git history is the archive.
