# Lab 9 homework — simulate a failed release

## Task

1. Create a branch for the failed-release simulation.
2. Break something on purpose by changing an expected value in a test so it fails.
3. Open a pull request and watch GitHub Actions.

## H1 – Failed Release Simulation

### 1. Which job failed? At which step?

The `test` job failed during the test workflow. The intentional pytest failure produced an assertion error. The Ruff formatting check also reported a formatting issue in the temporary test file.

### 2. Key error log

`AssertionError: Failed release simulation: expected 1, got 2`

The RED run also reported a Ruff formatting error before the test file was formatted.

### 3. Did the Docker job run? Why or why not?

No. In the RED run, the `test` job failed and the `docker` job was skipped because the Docker job declares `needs: test`.

In the GREEN run, the `test` job passed, so the Docker job ran and completed successfully.

### 4. Could this change be merged with branch protection on?

No. The intentional test failure caused the required CI check to fail. If branch protection requires the test check to pass, the failing change cannot be merged.

### 5. How was the failure fixed?

The intentional failure was fixed by restoring `actual = 1` and updating the test description. Ruff formatting was also applied.

- RED commit: [2c1be5e](https://github.com/vinhdu1233-tech/assistant-core-team05/commit/2c1be5e)
- GREEN commit: [140790f](https://github.com/vinhdu1233-tech/assistant-core-team05/commit/140790f)

### 6. Evidence

- RED Actions run: [Run 47895429390](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/47895429390) — `test` failed and `docker` was skipped.
- GREEN Actions run: [Run 47897036228](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/47897036228) — both `test` and `docker` succeeded.
- Screenshots: include the actual RED and GREEN GitHub Actions screenshots with this worksheet.

## H2 – Twelve-Factor App

### Factor X: Dev/prod parity

The project partially applies Dev/prod parity by running automated tests and code-quality checks through GitHub Actions when changes are pushed or a pull request is opened. The updated workflow also includes a Docker job that depends on the test job, but successful Docker execution must be verified through the new GREEN run before claiming the complete workflow has passed.

## Evidence screenshots

### RED – Failed release (Run #425)
![RED run: test failed and docker skipped](../evidence/m6-red-run.png)

### GREEN – Successful release (Run #427)
![GREEN run: test and docker succeeded](../evidence/m6-green-run.png)
