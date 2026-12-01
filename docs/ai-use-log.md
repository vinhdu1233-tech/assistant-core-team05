# AI Use Log — Lab 08

## H1 — AI-assisted function and tests

AI assistance was used to draft the `normalize_user_text()` helper and its tests.

### Function
`src/assistant_core/input_utils.py`

The function normalizes user-provided text by:
- handling `None`;
- trimming leading and trailing whitespace;
- collapsing repeated whitespace;
- returning an empty string for blank input.

### Tests
`tests/test_input_utils.py`

Seven tests were added, including edge cases:
1. Regular text
2. Leading/trailing whitespace
3. Repeated spaces
4. Newlines and tabs
5. Empty string
6. Whitespace-only input
7. `None`

The implementation and tests were reviewed and executed locally with pytest.
