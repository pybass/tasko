"""Entry point: data-dir resolution."""

from pathlib import Path

import pytest

from tasko.cli.main import _resolve_db_path, app


class TestResolveDbPath:
    """Explicit directory → XDG default; the file name is fixed."""

    def test_explicit_dir(self, tmp_path: Path) -> None:
        """An explicit directory wins over the default."""
        assert _resolve_db_path(tmp_path) == tmp_path / "tasko.db"

    def test_xdg_data_home(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        """XDG_DATA_HOME provides the default parent directory."""
        monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "xdg"))
        assert _resolve_db_path(None) == tmp_path / "xdg" / "tasko" / "tasko.db"

    def test_home_fallback(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Without XDG_DATA_HOME the default under the home directory is used."""
        monkeypatch.delenv("XDG_DATA_HOME", raising=False)
        assert _resolve_db_path(None) == Path.home() / ".local" / "share" / "tasko" / "tasko.db"


class TestParseBody:
    """A body that starts with a hyphen is a value, not an option."""

    @pytest.mark.parametrize("tokens", [["add", "t", "--body", "- item"], ["edit", "1", "--body", "- item"]])
    def test_leading_hyphen(self, tokens: list[str]) -> None:
        _, bound, _ = app.parse_args(tokens)
        assert bound.kwargs["body"] == "- item"
