"""Pytest settings shared by the whole repository."""

import sys

# The library supports Python 3.8 to 3.12, but the development helpers in
# scripts/ (and their tests) need Click and newer syntax. Those tools are only
# installed on Python 3.12 or newer, so older Pythons skip them.
collect_ignore_glob = []
if sys.version_info < (3, 12):
    collect_ignore_glob = [
        "scripts/*",
        "tests/test_skills.py",
        "tests/test_suppression_inventory.py",
        "tests/test_worktree_bootstrap.py",
        "tests/test_worktree_prune.py",
    ]
