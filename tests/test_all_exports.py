import importlib
import pkgutil

import pytest

PACKAGES = [
    "calaccess_processed",
    "calaccess_processed_elections",
    "calaccess_processed_filings",
    "calaccess_processed_flatfiles",
]


def modules_with_all():
    names = []
    for package in PACKAGES:
        module = importlib.import_module(package)
        for info in pkgutil.walk_packages(module.__path__, f"{package}."):
            if "migrations" in info.name:
                continue
            if hasattr(importlib.import_module(info.name), "__all__"):
                names.append(info.name)
    return names


@pytest.mark.parametrize("name", modules_with_all())
def test_every_name_in_all_exists(name):
    """Every name a module lists in __all__ exists, so `import *` works."""
    module = importlib.import_module(name)
    missing = [item for item in module.__all__ if not hasattr(module, item)]
    assert missing == []
