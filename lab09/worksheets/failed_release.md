# Lab 09 – M6: Failed Release Simulation

## H1 – Failed Release Simulation

### 1. Which job failed? At which step?

The failed job was `CI / test`.

The intentional failing test caused the pytest step to fail. The Ruff formatting check also reported that `tests/test_failed_release_simulation.py` needed formatting.

### 2. Key error log

Pytest error:

`AssertionError: Failed release simulation: expected 1, got 2`

Pytest summary:

`1 failed, 390 passed, 1 warning`

Ruff formatting error:

`Would reformat: tests/test_failed_release_simulation.py`

### 3. Did the Docker job run? Why or why not?

No. The current GitHub Actions workflow defines only one job named `test`. There is no separate Docker job in this workflow, so no Docker job was executed or skipped.

### 4. Could this change be merged with branch protection on?

The intentional failing test caused the required CI checks to fail. If branch protection requires these checks to pass, the pull request cannot be merged until the failure is fixed.

### 5. How was the failure fixed?

The intentional test failure was fixed by changing `actual = 2` to `actual = 1` and applying Ruff formatting.

Fix commit: `3e2442e` – `fix(lab09): restore passing release simulation test`

After pushing the fix, GitHub Actions completed successfully and all checks turned green.

### 6. Evidence

- Red CI: screenshot of the failed `CI / test` job and its error log.
- Green CI: screenshot of the successful checks after commit `3e2442e`.

## H2 – Twelve-Factor App

### Factor X: Dev/prod parity

The project applies the Dev/prod parity principle partially by running automated tests and code-quality checks through the same GitHub Actions workflow whenever changes are pushed or a pull request is opened. However, the current workflow does not define a production deployment or Docker job, so full development-to-production parity is not demonstrated.
