# Lab 08 — Team 05

Use the existing repository root, not a separate starter project. The instructor's Lab 08 guard hook, security tests, regression scaffold, red-team runner and worksheets are integrated without replacing Lab 07 code.

## Run from repository root

```powershell
python -m pip install -e .
python -m pytest -q
python redteam/run_redteam.py
```

G1 intentionally leaves R02/R03 patterns for M1 (#74). M2 (#75) adds three genuine Lab07 regressions. M4 (#76) exchanges partner cases; M5 (#77) verifies security and mitigations; M6 (#78) records evidence. M3 (#73) coordinates integration and final validation. Do not tag v0.8-tested until all required tests and actual exchange evidence are complete.

Runtime results are not yet verified. Use only authorized local tests and synthetic data. Instructor: https://github.com/CSC10014-at-fit-hcmus/public_materials/tree/main/lab08

AI assistance: ChatGPT adapted the starter hook to existing service code and prepared integration documentation; review and run tests before acceptance.
