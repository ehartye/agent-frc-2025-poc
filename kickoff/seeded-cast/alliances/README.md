# Kickoff Alliance Folder (`agent-frc/concept-alliance@1`)

Drop any `*.json` file with `"schema": "agent-frc/concept-alliance@1"` into this folder to include it
in the round-robin empirical meta matrix and Kickoff Student-Pod Alliance Tournament:

```sh
npm run meta:discover -- --scenario <scenario.json> --alliances-dir <this-folder> --text
```

Student pods of 3 can copy `baseline-cyclers.json` to `pod-<name>.json`, edit their `"authors"`,
point each `"slot"` at shared or custom `bots/`, `behaviors/`, `custom_behaviors/`, and `drivers/`,
and commit their file without conflicting with other pods.
