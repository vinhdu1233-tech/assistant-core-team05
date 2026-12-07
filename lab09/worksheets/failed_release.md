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

The current M6 branch still uses the old `.github/workflows/ci.yml`, which contains only the `test` job and has no separate Docker job.

M5's PR #92 adds a separate `docker` job with `needs: test`, but that PR is still open and has not been integrated into this M6 branch.

Therefore, the red and green CI runs on this M6 branch do not exercise the Docker gate. They cannot demonstrate that the Docker job is skipped when the test job fails.

The Docker-gate acceptance criterion is still pending integration and verification.

### 4. Could this change be merged with branch protection on?

The intentional failing test caused the required CI checks in the current workflow to fail. If branch protection requires these checks to pass, the pull request cannot be merged until the failure is fixed.

The Docker-gate behavior has not yet been verified on this branch.

### 5. How was the failure fixed?

The intentional test failure was fixed by changing `actual = 2` to `actual = 1` and applying Ruff formatting.

Fix commit: `3e2442e` – `fix(lab09): restore passing release simulation test`

After pushing the fix, GitHub Actions completed successfully for the workflow currently present on this M6 branch.

### 6. Evidence

- Red CI: screenshot of the failed `CI / test` job and its error log. This demonstrates the intentional test failure.
- Green CI: screenshot of the successful checks after commit `3e2442e`. This demonstrates that the intentional failure was fixed.
- Docker gate: not yet verified by the current M6 red/green runs. Verification must be repeated after M5's workflow and the required Docker build inputs are integrated.
- M5 integration dependency: PR #92 adds the Docker job with `needs: test`, but its latest Docker build currently fails because the required Dockerfile is not present on the PR merge checkout. M2/M4 integration dependencies remain to be resolved.

## H2 – Twelve-Factor App

### Factor X: Dev/prod parity

The project applies the Dev/prod parity principle partially by running automated tests and code-quality checks through the same GitHub Actions workflow whenever changes are pushed or a pull request is opened. However, the current M6 workflow does not define a production deployment or Docker job, so full development-to-production parity is not demonstrated.
