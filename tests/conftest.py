"""
Test configuration for climate-ref-ilamb.

Shared fixtures are provided by the ``climate_ref`` pytest plugin,
auto-discovered via the ``pytest11`` entry point when ``climate-ref[test]``
is installed.
"""

import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add custom CLI options for regression testing."""
    parser.addoption(
        "--force-regen",
        action="store_true",
        default=False,
        dest="force_regen",
        help="Regenerate regression test data",
    )
