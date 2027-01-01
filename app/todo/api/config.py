import os


class Config:
    DATABASE_URL = os.getenv(
        "DATABASE_URL", "postgresql://postgres@localhost:5432/postgres"
    )
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
