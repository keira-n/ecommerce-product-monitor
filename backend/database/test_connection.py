from sqlalchemy import text

from backend.database.connection import engine


def test_connection():
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT
                    current_database(),
                    current_user,
                    current_timestamp,
                    version()
            """)
        )

        database, user, timestamp, version = result.one()

        print("Database connection successful!")
        print(f"Database: {database}")
        print(f"User: {user}")
        print(f"Timestamp: {timestamp}")
        print(f"Version: {version}")


if __name__ == "__main__":
    test_connection()