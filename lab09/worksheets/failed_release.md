# Lab 9 homework — simulate a failed release

## Task

1. Create a branch for the failed-release simulation.
2. Break something on purpose by changing an expected value in a test so it fails.
3. Open a pull request and watch GitHub Actions.

## H1 – Failed Release Simulation

| Question | Your answer |
|---|---|
| Which job failed? At which step? | The `test` job failed during the pytest step because the intentional failing test did not pass. In the earlier CI run, Ruff formatting also reported that `tests/test_failed_release_simulation.py` needed formatting. |
| Paste the key error line from the log | `AssertionError: Failed release simulation: expected 1, got 2` |
| Did the `docker` job run? Why / why not? | The updated workflow defines the `docker` job with `needs: test`. Therefore, when the `test` job fails, the `docker` job should be skipped. This behavior still needs to be demonstrated using a new RED Actions run after integrating the updated workflow from PR #92. |
| Could this change be merged with branch protection on? | No. If branch protection requires the `test` check to pass, the pull request cannot be merged while the intentional test failure remains. |
| How did you fix it (commit link)? | The earlier fix changed `actual = 2` to `actual = 1` and applied Ruff formatting. Commit: `3e2442e`. The simulation must be repeated against the updated workflow before this evidence is considered complete. |

### Evidence — RED and GREEN runs

- **RED Actions run:** Pending. Add the exact GitHub Actions URL after rerunning the intentional pytest failure. The screenshot must show `test` failed and `docker` skipped.
- **GREEN Actions run:** Pending. Add the exact GitHub Actions URL after restoring the passing test. The screenshot must show both `test` and `docker` successful.
- **Commit links:** Add the actual GitHub commit URLs for the intentional failure and its fix after the new simulation.
- Do not use the earlier red/green runs as evidence of Docker job behavior because they did not run against the updated workflow.

## H2 – Twelve-Factor App

### Factor X: Dev/prod parity

The project partially applies Dev/prod parity by running automated tests and code-quality checks through GitHub Actions when changes are pushed or a pull request is opened. The updated workflow also includes a Docker job that depends on the test job, but successful Docker execution must be verified through the new GREEN run before claiming the complete workflow has passed.
