"""Smoke test for the package install.

What it does: checks that `proofline` is installed and importable from the src layout.
Why it exists: a broken build config should fail CI before any feature test runs.
What it must never do: call a CLI or spend quota.
"""

from importlib.metadata import version

import proofline


def test_package_is_installed_and_importable() -> None:
    """The import resolves to the src package and the distribution has metadata."""
    assert proofline.__doc__
    assert version("proofline") == "0.1.0"
