import fakeredis
import pytest
from app import create_app
from app.db import CREATE_TABLE, connect
from config import Config


@pytest.fixture
def app():
    # Each test gets its own empty table, so it never touches the real one.
    with connect(Config.DATABASE_URL) as db:
        db.execute("CREATE SCHEMA todo_test")
    url = Config.DATABASE_URL + "?options=-csearch_path%3Dtodo_test"
    with connect(url) as db:
        db.execute(CREATE_TABLE)
    app = create_app(
        {"TESTING": True, "DATABASE_URL": url, "REDIS_URL": Config.REDIS_URL}
    )
    app.extensions["redis"] = fakeredis.FakeRedis(decode_responses=True)
    yield app
    with connect(Config.DATABASE_URL) as db:
        db.execute("DROP SCHEMA todo_test CASCADE")


@pytest.fixture
def client(app):
    return app.test_client()
