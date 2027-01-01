from app.db import CREATE_TABLE, connect
from config import Config

with connect(Config.DATABASE_URL) as db:
    db.execute(CREATE_TABLE)
