import pytest

from auditlane.config import _bool_env


@pytest.mark.parametrize("value", ["1", "true", "TRUE", "yes", "On", "  true  "])
def test_bool_env_recognizes_true_tokens(monkeypatch, value):
    monkeypatch.setenv("AUDITLANE_TEST_FLAG", value)
    assert _bool_env("AUDITLANE_TEST_FLAG", False) is True


@pytest.mark.parametrize("value", ["0", "false", "FALSE", "no", "Off", "  false  "])
def test_bool_env_recognizes_false_tokens(monkeypatch, value):
    monkeypatch.setenv("AUDITLANE_TEST_FLAG", value)
    assert _bool_env("AUDITLANE_TEST_FLAG", True) is False


@pytest.mark.parametrize("default", [True, False])
@pytest.mark.parametrize("value", ["tru", "enabled", "", "2", "perhaps"])
def test_bool_env_preserves_default_for_unrecognized_tokens(monkeypatch, value, default):
    monkeypatch.setenv("AUDITLANE_TEST_FLAG", value)
    assert _bool_env("AUDITLANE_TEST_FLAG", default) is default


def test_bool_env_uses_default_when_unset(monkeypatch):
    monkeypatch.delenv("AUDITLANE_TEST_FLAG", raising=False)
    assert _bool_env("AUDITLANE_TEST_FLAG", True) is True
    assert _bool_env("AUDITLANE_TEST_FLAG", False) is False
