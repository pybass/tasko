"""Shared fixtures for the whole test suite."""

from collections.abc import Iterator
from pathlib import Path

import pytest

from tasko.core.core import Core


@pytest.fixture
def core(tmp_path: Path) -> Iterator[Core]:
    """Core over a fresh temporary database."""
    core = Core(tmp_path / "tasko.db")
    yield core
    core.close()
