from dataclasses import FrozenInstanceError

import pytest

from review_intelligence.persistence.postgres_config import (
    load_postgres_config,
)


@pytest.fixture(autouse=True)
def clear_postgres_environment(monkeypatch):
    variables = [
        "POSTGRES_HOST",
        "POSTGRES_PORT",
        "POSTGRES_DB",
        "POSTGRES_USER",
        "POSTGRES_PASSWORD",
    ]

    for variable in variables:
        monkeypatch.delenv(variable, raising=False)


@pytest.fixture
def env_file(tmp_path):
    path = tmp_path / ".env"

    path.write_text(
        "POSTGRES_DB=test_db\n"
        "POSTGRES_USER=test_user\n"
        "POSTGRES_PASSWORD=test_password\n"
        "POSTGRES_HOST=127.0.0.1\n"
        "POSTGRES_PORT=5433\n",
        encoding="utf-8",
    )

    return path


def test_load_postgres_config(env_file):
    config = load_postgres_config(env_file)

    assert config.host == "127.0.0.1"
    assert config.port == 5433
    assert config.dbname == "test_db"
    assert config.user == "test_user"
    assert config.password == "test_password"


def test_default_host_and_port(tmp_path):
    path = tmp_path / ".env"

    path.write_text(
        "POSTGRES_DB=test_db\n"
        "POSTGRES_USER=test_user\n"
        "POSTGRES_PASSWORD=test_password\n",
        encoding="utf-8",
    )

    config = load_postgres_config(path)

    assert config.host == "127.0.0.1"
    assert config.port == 5432


def test_environment_variables_override_file(env_file, monkeypatch):
    monkeypatch.setenv("POSTGRES_PORT", "5434")

    config = load_postgres_config(env_file)

    assert config.port == 5434


@pytest.mark.parametrize(
    "variable",
    ["POSTGRES_DB", "POSTGRES_USER", "POSTGRES_PASSWORD"],
)
def test_empty_required_variable(env_file, monkeypatch, variable):
    monkeypatch.setenv(variable, "")

    with pytest.raises(ValueError, match=f"{variable} is required"):
        load_postgres_config(env_file)


@pytest.mark.parametrize("port", ["abc", "0", "65536", "-1", ""])
def test_invalid_port(env_file, monkeypatch, port):
    monkeypatch.setenv("POSTGRES_PORT", port)

    with pytest.raises(ValueError, match="POSTGRES_PORT"):
        load_postgres_config(env_file)


def test_empty_host(env_file, monkeypatch):
    monkeypatch.setenv("POSTGRES_HOST", "")

    with pytest.raises(ValueError, match="POSTGRES_HOST"):
        load_postgres_config(env_file)


def test_password_hidden_from_repr(env_file):
    config = load_postgres_config(env_file)

    assert "test_password" not in repr(config)


def test_config_is_immutable(env_file):
    config = load_postgres_config(env_file)

    with pytest.raises(FrozenInstanceError):
        config.port = 5434


def test_missing_required_variables(tmp_path):
    path = tmp_path / ".env"
    path.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="POSTGRES_DB is required"):
        load_postgres_config(path)