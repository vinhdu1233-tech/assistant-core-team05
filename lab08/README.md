# Lab 08 — Team 05

Use the existing repository root, not a separate starter project. Lab 08 extends Lab 07 with the instructor's injection guard, pre-routing check, security tests, regression tests, red-team runner and worksheets.

## Fresh environment (Windows PowerShell)

From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
python -m pytest -q
python redteam/run_redteam.py
python -m ruff check .
python -m ruff format --check .
```

## Completed integration

- M3 (#73, PR #79): starter integration and API compatibility fixes.
- M1 (#74, PR #83): G1 R02/R03 injection patterns and focused guard tests, merged into the integration branch.
- M2 (#75, PR #80): three Lab 07 regression fixes/tests (thesis eligibility, student-card replacement fee/source, raw input length); instructor greeting control retained.

## Verified baseline

Results below refer to integration commit `35687a5`, before this documentation update.

- [Full PR CI #46654259903](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/46654259903): 374 passed, 0 failed, 1 non-blocking Starlette deprecation warning; Ruff lint and format passed (68 files in CI).
- [Security CI #46654259920](https://github.com/vinhdu1233-tech/assistant-core-team05/actions/runs/46654259920): 60 focused security/M1 tests passed, 374 full tests passed, starter red-team 12/12 passed; R02/R03 returned the injection guard refusal.
- Leader's local Windows run on the same integration head: 374 passed, 1 warning; starter red-team 12/12; Ruff lint passed; 69 files already formatted.

## Remaining work before release

- M4 (#76): actual authorized partner red-team exchange, execution of received cases, and evidence/report.
- M5 (#77, PR #81): security test integration and verified mitigation evidence; separate review/CI required.
- M6 (#78, PR #82): completed failure catalogue and exchange documentation, at least three distinct implemented and tested mitigations with evidence, and assigned H1/H2 deliverables.
- M3 (#73): review/integrate remaining contributions, rerun full validation, verify deliverables and only then create `v0.8-tested`.

Starter 12/12 is not evidence of a completed partner exchange. The worksheets in this integration are templates, not completed submissions. Use only authorized local tests and synthetic data.

Instructor: https://github.com/CSC10014-at-fit-hcmus/public_materials/tree/main/lab08

AI assistance: ChatGPT adapted the starter hook to existing service code and prepared integration documentation. Team members reviewed the code and supplied the recorded test evidence.
