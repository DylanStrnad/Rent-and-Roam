import os

import psycopg2


def get_connection():
    return psycopg2.connect(
        database=os.environ.get("DB_NAME", "test_db"),
        user=os.environ.get("DB_USER", "postgres"),
        password=os.environ.get("DB_PASSWORD"),
        host=os.environ.get("DB_HOST", "localhost"),
    )
