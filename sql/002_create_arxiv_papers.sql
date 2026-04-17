CREATE TABLE IF NOT EXISTS arxiv_papers (
    id TEXT PRIMARY KEY,
    submitter TEXT,
    authors TEXT,
    title TEXT NOT NULL,
    comments TEXT,
    journal_ref TEXT,
    doi TEXT,
    report_no TEXT,
    categories TEXT,
    license TEXT,
    abstract TEXT,
    versions JSONB,
    update_date DATE,
    authors_parsed JSONB,
    embedding VECTOR(1536)
);

CREATE INDEX IF NOT EXISTS idx_arxiv_papers_categories
    ON arxiv_papers (categories);

CREATE INDEX IF NOT EXISTS idx_arxiv_papers_update_date
    ON arxiv_papers (update_date);