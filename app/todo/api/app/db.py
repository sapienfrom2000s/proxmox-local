import psycopg
from flask import current_app
from psycopg.rows import dict_row

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS todos (
    id text PRIMARY KEY,
    title text NOT NULL,
    done boolean NOT NULL,
    created_at text NOT NULL,
    priority integer NOT NULL DEFAULT 0
)
"""


def connect(url):
    return psycopg.connect(url, connect_timeout=5, row_factory=dict_row)


def get_db():
    """Use it in a "with" block: it saves the changes and closes the connection."""
    return connect(current_app.config["DATABASE_URL"])
