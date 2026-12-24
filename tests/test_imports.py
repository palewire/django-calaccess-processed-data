import importlib
import pkgutil

import pytest

PACKAGES = [
    "calaccess_processed",
    "calaccess_processed_elections",
    "calaccess_processed_filings",
    "calaccess_processed_flatfiles",
]


def module_names():
    names = []
    for package in PACKAGES:
        module = importlib.import_module(package)
        names.extend(
            info.name for info in pkgutil.walk_packages(module.__path__, f"{package}.")
        )
    return names


@pytest.mark.parametrize("name", module_names())
def test_module_imports(name):
    """Every module in the released apps imports cleanly (catches import cycles)."""
    importlib.import_module(name)
