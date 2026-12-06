"""Run the first FinData ingestion: BCB Meta Selic -> PostgreSQL Bronze."""

from __future__ import annotations

import argparse
from datetime import date, timedelta

from dotenv import load_dotenv

from findata.sources.bcb import fetch_meta_selic
from findata.storage.postgres import create_db_engine, upsert_meta_selic


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest daily Meta Selic observations from BCB SGS.")
    parser.add_argument("--start", type=date.fromisoformat, default=date.today() - timedelta(days=365),
                        help="Start date (YYYY-MM-DD); defaults to the last 365 days.")
    parser.add_argument("--end", type=date.fromisoformat, default=date.today(),
                        help="End date (YYYY-MM-DD); defaults to today.")
    args = parser.parse_args()

    load_dotenv()
    observations = fetch_meta_selic(args.start, args.end)
    engine = create_db_engine()
    try:
        count = upsert_meta_selic(engine, observations)
        print(f"Meta Selic ingestion completed: {count} observations upserted.")
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
