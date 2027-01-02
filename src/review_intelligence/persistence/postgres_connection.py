import psycopg

from review_intelligence.persistence.postgres_config import (
    PostgresConfig,
)


def connect_postgres(config: PostgresConfig) -> psycopg.Connection:
    return psycopg.connect(
        host=config.host,
        port=config.port,
        dbname=config.dbname,
        user=config.user,
        password=config.password,
        connect_timeout=5,
    )