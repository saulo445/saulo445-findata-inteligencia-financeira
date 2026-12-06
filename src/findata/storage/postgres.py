"""PostgreSQL persistence for BCB Selic observations."""

from __future__ import annotations

import os
from datetime import date
from typing import Any

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


def build_database_url() -> str:
    """Build a SQLAlchemy URL from environment variables."""
    required = ("POSTGRES_DB", "POSTGRES_USER", "POSTGRES_PASSWORD")
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(f"Missing database environment variables: {', '.join(missing)}")
    from sqlalchemy.engine import URL

    return URL.create(
        "postgresql+psycopg",
        username=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.environ["POSTGRES_DB"],
    ).render_as_string(hide_password=False)


def create_db_engine() -> Engine:
    return create_engine(build_database_url(), pool_pre_ping=True)


def upsert_selic(engine: Engine, observations: list[dict[str, Any]]) -> int:
    """Idempotently upsert observations into bronze.bcb_selic_daily."""
    if not observations:
        return 0
    statement = text("""
        INSERT INTO bronze.bcb_selic_daily (observation_date, value, series_code, source)
        VALUES (:date, :value, :series_code, :source)
        ON CONFLICT (observation_date, series_code)
        DO UPDATE SET value = EXCLUDED.value, collected_at = CURRENT_TIMESTAMP
    """)
    rows = [
        {"date": row["date"], "value": row["value"], "series_code": 432,
         "source": "Banco Central do Brasil - SGS"}
        for row in observations
    ]
    with engine.begin() as connection:
        connection.execute(statement, rows)
    return len(rows)
