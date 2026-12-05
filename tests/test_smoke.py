import importlib

import pytest

PACKAGES = [
    "netclair",
    "netclair.core",
    "netclair.core.checks",
    "netclair.platform",
    "netclair.messages",
    "netclair.ui",
]


@pytest.mark.parametrize("name", PACKAGES)
def test_package_imports(name: str) -> None:
    module = importlib.import_module(name)
    assert module.__doc__
