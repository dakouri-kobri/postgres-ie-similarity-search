import json
from pathlib import Path
from typing import Iterator

import psycopg
from tqdm import tqdm


INSERT_SQL = """
INSERT INTO arxiv_papers (
    id,
    submitter,
    authors,
    title,
    comments,
    journal_ref,
    doi,
    report_no,
    categories,
    license,
    abstract,
    versions,
    update_date,
    authors_parsed,
    embedding
)
VALUES (
    %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s,
    %s, %s::jsonb, %s, %s::jsonb, %s
)
ON CONFLICT (id) DO NOTHING;
"""


def _safe_date(value: str | None) -> str | None:
    if not value:
        return None
    return value[:10]


def iter_jsonl_records(path: Path, limit: int | None = None) -> Iterator[dict]:
    with path.open("r", encoding="utf-8") as file:
        for index, line in enumerate(file):
            if limit is not None and index >= limit:
                break
            line = line.strip()
            if not line:
                continue
            yield json.loads(line)


def normalize_record(record: dict) -> tuple:
    return (
        record.get("id"),
        record.get("submitter"),
        record.get("authors"),
        record.get("title"),
        record.get("comments"),
        record.get("journal-ref"),
        record.get("doi"),
        record.get("report-no"),
        record.get("categories"),
        record.get("license"),
        record.get("abstract"),
        json.dumps(record.get("versions", [])),
        _safe_date(record.get("update_date")),
        json.dumps(record.get("authors_parsed", [])),
        None,  # embeddings can be added later
    )


def load_records(
    conn: psycopg.Connection,
    dataset_path: Path,
    batch_size: int = 500,
    limit: int | None = None,
) -> int:
    total_inserted = 0
    batch: list[tuple] = []

    with conn.cursor() as cur:
        for record in tqdm(
            iter_jsonl_records(dataset_path, limit=limit),
            desc="Loading arXiv records",
        ):
            batch.append(normalize_record(record))

            if len(batch) >= batch_size:
                cur.executemany(INSERT_SQL, batch)
                conn.commit()
                total_inserted += len(batch)
                batch.clear()

        if batch:
            cur.executemany(INSERT_SQL, batch)
            conn.commit()
            total_inserted += len(batch)

    return total_inserted