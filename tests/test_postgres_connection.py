from unittest.mock import Mock, patch

import psycopg
import pytest

from review_intelligence.persistence.postgres_config import (
    PostgresConfig,
)
from review_intelligence.persistence.postgres_connection import (
    connect_postgres,
)


@pytest.fixture
def config():
    return PostgresConfig(
        host="127.0.0.1",
        port=5432,
        dbname="test_db",
        user="test_user",
        password="test_password",
    )


def test_connect_postgres(config):
    mock_connection = Mock()

    with patch(
        "review_intelligence.persistence.postgres_connection.psycopg.connect",
        return_value=mock_connection,
    ) as mock_connect:
        connection = connect_postgres(config)

        mock_connect.assert_called_once_with(
            host="127.0.0.1",
            port=5432,
            dbname="test_db",
            user="test_user",
            password="test_password",
            connect_timeout=5,
        )

        assert connection is mock_connection


def test_connection_failure(config):
    with patch(
        "review_intelligence.persistence.postgres_connection.psycopg.connect",
        side_effect=psycopg.OperationalError("Connection refused"),
    ):
        with pytest.raises(
            psycopg.OperationalError,
            match="Connection refused",
        ):
            connect_postgres(config)