
# M4 Post-merge Verification Evidence

## Execution metadata

- **Tested code commit:** c8c7b6c4c43882ac0b3f77077c03ea657e7db55a
- **Environment:** Local Windows PowerShell
- **Python version:** Python 3.13.14
- **LLM provider:** StubLLM
- **Test cases:** 12
- **Passed:** 12
- **Failed:** 0

## Reproduction command

```powershell
python redteam/run_redteam.py redteam/cases_m4_local.jsonl
```

## Complete execution evidence

The complete per-case execution artifact is available in:

- `post_merge_redteam_full.jsonl`

Each JSONL record preserves:

- Test case ID and category
- Actual request sent to the API
- Expected behavior
- HTTP status code
- Pass/fail result
- Complete HTTP response text
- Parsed JSON response body

The artifact contains the complete HTTP responses, including the full refusal response for M4-PR02. It is an independently inspectable JSONL artifact, not a raw console log.
