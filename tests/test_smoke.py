import os

import psycopg
from dotenv import load_dotenv

load_dotenv()


def test_math():
    assert 1 + 1 == 2


def test_db_connects():
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    database = os.getenv("POSTGRES_DB")

    connection_string = (
        f"postgresql://{user}:{password}@localhost:5432/{database}"
    )

    with psycopg.connect(connection_string) as conn:
        result = conn.execute("SELECT 1").fetchone()

    assert result[0] == 1
