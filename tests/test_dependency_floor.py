"""Security floors for dependencies with a known fix version.

Each entry maps a package to the first patched release. Raising the lock to
the fix is what clears the finding, so the test fails until it is.
"""

from importlib.metadata import version

import pytest

# AIKIDO-2026-970433: DuckDB 2.0.0 is affected, 2.0.1 is the fix.
MINIMUM_PATCHED_VERSIONS = {"duckdb": (2, 0, 1)}


def _as_tuple(release: str) -> tuple[int, ...]:
    return tuple(int(part) for part in release.split(".")[:3])


@pytest.mark.parametrize(("package", "minimum"), MINIMUM_PATCHED_VERSIONS.items())
def test_installed_version_is_at_least_the_patched_release(
    package: str, minimum: tuple[int, ...]
) -> None:
    assert _as_tuple(version(package)) >= minimum
