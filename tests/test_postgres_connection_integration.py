import os

import pytest

from review_intelligence.persistence.postgres_config import (
    load_postgres_config,
)
from review_intelligence.persistence.postgres_connection import (
    connect_postgres,
)


@pytest.mark.skipif(
    os.getenv("RUN_POSTGRES_INTEGRATION") != "1",
    reason="PostgreSQL integration tests are disabled",
)
def test_real_postgres_connection():
    config = load_postgres_config()

    with connect_postgres(config) as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT current_database(), current_user;"
            )

            result = cursor.fetchone()

            assert result == (config.dbname, config.user)

    assert connection.closed