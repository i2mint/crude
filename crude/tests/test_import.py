"""Smoke test: the package imports (the other test here drives a browser and is not run in CI)."""


def test_package_imports():
    import crude

    assert crude.__name__ == "crude"
