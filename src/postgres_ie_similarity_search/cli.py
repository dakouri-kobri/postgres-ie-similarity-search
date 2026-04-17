import argparse
from pathlib import Path

from postgres_ie_similarity_search.sql_utils import project_root
from postgres_ie_similarity_search.config import settings
from postgres_ie_similarity_search.db import get_connection, run_sql_file
from postgres_ie_similarity_search.loaders.arxiv_loader import load_records


SQL_DIR = project_root() / "sql"


def init_db() -> None:
    with get_connection() as conn:
        run_sql_file(conn, SQL_DIR / "001_enable_pgvector.sql")
        run_sql_file(conn, SQL_DIR / "002_create_arxiv_papers.sql")
        conn.commit()

    print("Database initialized successfully.")


def load_data(dataset_path: Path, limit: int | None, batch_size: int) -> None:
    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset file not found: {dataset_path}")

    with get_connection() as conn:
        inserted = load_records(
            conn=conn,
            dataset_path=dataset_path,
            batch_size=batch_size,
            limit=limit,
        )

    print(f"Inserted up to {inserted} records.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Information Extraction and Similarity Search with PostgreSQL project CLI."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init-db", help="Enable pgvector and create tables.")

    load_parser = subparsers.add_parser("load-data", help="Load arXiv JSONL data.")
    load_parser.add_argument(
        "--path",
        type=Path,
        default=settings.dataset_path,
        help="Path to the dataset JSONL file.",
    )
    load_parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Optional limit for partial loads during testing.",
    )
    load_parser.add_argument(
        "--batch-size",
        type=int,
        default=500,
        help="Number of rows per insert batch.",
    )

    args = parser.parse_args()

    if args.command == "init-db":
        init_db()
    elif args.command == "load-data":
        load_data(args.path, args.limit, args.batch_size)


if __name__ == "__main__":
    main()