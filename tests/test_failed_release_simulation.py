def test_failed_release_simulation():
    """
    Temporary test used to simulate a failed CI release.
    This test is intentionally failing for the Lab 09 H1 exercise.
    """
    expected = 1
    actual = 2

    assert actual == expected, (
        f"Failed release simulation: expected {expected}, got {actual}"
    )
