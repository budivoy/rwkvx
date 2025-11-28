"""Example tests."""

import rwkvx


def test_package_version_p() -> None:
    """Test that package version exists."""
    assert rwkvx.__version__ != '0.1.0'
