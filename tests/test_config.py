from __future__ import annotations

import pytest

from bot.config import Config, _parse_user_ids


def test_parse_user_ids_accepts_comma_separated_values() -> None:
    assert _parse_user_ids("123, 456,123") == frozenset({123, 456})


@pytest.mark.parametrize("value", ["abc", "1,-2", "0", "1,,2"])
def test_parse_user_ids_rejects_invalid_values(value: str) -> None:
    with pytest.raises(ValueError):
        _parse_user_ids(value)


def test_config_requires_allowlist_outside_dry_run(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "test-token")
    monkeypatch.setenv("DOPRAX_API_KEY", "test-key")
    monkeypatch.setenv("DRY_RUN", "0")
    monkeypatch.delenv("TELEGRAM_ALLOWED_USER_IDS", raising=False)

    with pytest.raises(ValueError, match="TELEGRAM_ALLOWED_USER_IDS"):
        Config.load()


def test_config_loads_allowlist(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "test-token")
    monkeypatch.setenv("DOPRAX_API_KEY", "test-key")
    monkeypatch.setenv("DRY_RUN", "0")
    monkeypatch.setenv("TELEGRAM_ALLOWED_USER_IDS", "123,456")

    config = Config.load()

    assert config.allowed_telegram_user_ids == frozenset({123, 456})
