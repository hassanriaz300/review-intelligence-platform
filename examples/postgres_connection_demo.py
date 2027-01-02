from review_intelligence.persistence.postgres_config import (
    load_postgres_config,
)
from review_intelligence.persistence.postgres_connection import (
    connect_postgres,
)


def main() -> None:
    config = load_postgres_config()

    with connect_postgres(config) as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT current_database(), current_user;"
            )

            result = cursor.fetchone()

            if result is None:
                raise RuntimeError("No database information returned")

            database, user = result

            print("PostgreSQL connection successful")
            print(f"Database: {database}")
            print(f"User: {user}")


if __name__ == "__main__":
    main()