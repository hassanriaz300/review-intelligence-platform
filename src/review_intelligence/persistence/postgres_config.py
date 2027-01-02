import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import dotenv_values


@dataclass(frozen=True)
class PostgresConfig:
    host: str
    port: int
    dbname: str
    user: str
    password: str = field(repr=False)


def load_postgres_config(
    env_file: str | Path = ".env",
) -> PostgresConfig:
    settings = {
        **dotenv_values(env_file, interpolate=False),
        **os.environ,
    }

    def required(name: str) -> str:
        value = settings.get(name)

        if not value or not value.strip():
            raise ValueError(f"{name} is required")

        return value

    raw_port = settings.get("POSTGRES_PORT", "5432")

    try:
        port = int(raw_port)
    except (ValueError, TypeError):
        raise ValueError("POSTGRES_PORT must be an integer") from None

    if not 1 <= port <= 65535:
        raise ValueError("POSTGRES_PORT must be between 1 and 65535")

    host = settings.get("POSTGRES_HOST", "127.0.0.1")

    if not host or not host.strip():
        raise ValueError("POSTGRES_HOST must not be empty")

    return PostgresConfig(
        host=host,
        port=port,
        dbname=required("POSTGRES_DB"),
        user=required("POSTGRES_USER"),
        password=required("POSTGRES_PASSWORD"),
    )