# Information Extraction & Similarity Search with PostgreSQL, PG-Vector, & Python

This project explores arXiv research papers, performing information extraction using PostgreSQL, pgvector, and Python.

---

## Overview

This project builds a reproducible data workflow for storing and exploring scientific paper metadata from arXiv. It combines structured SQL analysis with vector-ready storage for later similarity search tasks.

---

## Project Summary

This project builds a reproducible workflow for storing, validating, and analyzing scientific paper metadata from arXiv. It combines relational SQL analysis with vector-based similarity search inside PostgreSQL using pgvector.

The repository is structured as a professional, git-versioned project with:

- reproducible local setup using `uv` and Docker
- SQL files organized by schema, checks, and analysis
- reusable Python modules for configuration, database access, and loading
- stage-based notebooks for validation, exploration, and interpretation

---

## Motivation

Scientific paper datasets contain both structured metadata and semantic information. This project explores how a single PostgreSQL database can support both:

- traditional information extraction with SQL
- trend analysis over time
- category-based filtering
- vector similarity search with embeddings
- simple relationship discovery through co-authorship matching

---

## What I Built

### 1. Database setup and data loading
- configured PostgreSQL with `pgvector` in Docker
- created a reusable schema for arXiv metadata and embeddings
- built a Python loader to ingest a sample arXiv dataset into PostgreSQL

### 2. Validation workflow
- added reusable SQL checks for row counts, sample inspection, schema verification, and embedding presence
- documented validation in a dedicated Stage 1 notebook

### 3. Analytical SQL workflows
Implemented reusable SQL queries for:

- retrieving papers in the `cs.AI` category
- tracking publication activity by year
- finding the least similar papers to a target paper using vector distance
- identifying approximate co-authorship links with a self-join

### 4. Notebook-based interpretation
Created stage-based Jupyter notebooks to:

- inspect query outputs
- visualize publication trends
- explain vector-distance results
- discuss limitations of string-based co-authorship matching

---

## Tech Stack

- Python
- uv
- PostgreSQL
- pgvector
- Docker / Docker Compose
- pgAdmin
- PyCharm Professional
- pytest
- Ruff
- Jupyter Notebook
- pandas
- psycopg

---

## Project Structure

```text
postgres-ie-similarity-search/
├─ data/
│  └─ ml-arxiv-embeddings_1000.json
├─ notebooks/
│  ├─ 01_stage1_validation.ipynb
│  ├─ 02_stage2_research_categories.ipynb
│  ├─ 03_stage3_publication_trends.ipynb
│  ├─ 04_stage4_vector_similarity.ipynb
│  └─ 05_stage5_coauthorship.ipynb
├─ sql/
│  ├─ analysis/
│  │  ├─ 001_cs_ai_papers.sql
│  │  ├─ 002_publication_trends_by_year.sql
│  │  ├─ 003_least_similar_papers.sql
│  │  └─ 004_coauthorship_pairs.sql   
│  ├─ checks/
│  │  ├─ 001_row_count.sql
│  │  ├─ 002_sample_records.sql
│  │  ├─ 003_pgvector_extension.sql
│  │  ├─ 004_non_null_core_fields.sql
│  │  ├─ 005_table_structure.sql
│  │  ├─ 006_category_inspection.sql
│  │  ├─ 007_sample_embedding_check.sql
│  │  └─ 008_embedded_rows.sql
│  └─ schema/
│     ├─ 001_enable_pgvector.sql
│     └─ 002_create_arxiv_papers.sql
├─ src/
│  └─ postgres_ie_similarity_search/
│     ├─ __init__.py
│     ├─ cli.py
│     ├─ config.py
│     ├─ db.py
│     ├─ notebook_utils.py
│     ├─ sql_utils.py
│     └─ loaders/
│        ├─ __init__.py
│        └─ arxiv_loader.py
├─ tests/
│  ├─ test_config.py
│  └─ test_loader_smoke.py
├─ .env.example
├─ .gitignore
├─ docker-compose.yml
├─ pyproject.toml
├─ README.md
└─ uv.lock
```
---

## Dataset

This project uses a sample arXiv dataset containing metadata and embeddings for scientific papers.
The dataset is stored locally and loaded into PostgreSQL through the project CLI. It is not intended as a full representation of the complete arXiv corpus, so analytical findings should be interpreted as sample-level results.

### Stage Breakdown

#### Stage 1 — Validation and setup
- initialize PostgreSQL with pgvector
- create the arxiv_papers table
- load the sample dataset
- validate schema, row counts, and embedding presence

#### Stage 2 — Research category exploration
- retrieve papers tagged with cs.AI
- handle multicategory strings with pattern matching
- inspect results in a notebook

#### Stage 3 — Publication trends over time
- extract year from update_date
- aggregate counts by year
- visualize the result in a notebook

#### Stage 4 — Vector similarity analysis
- use pgvector distance operators
- compare all papers against a target paper
- surface the least similar papers in the sample

#### Stage 5 — Co-authorship exploration
- perform a self-join on the paper table
- match submitter names against author lists
- identify approximate collaboration links

---

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd postgres-ie-similarity-search
```

2. Sync the Python environment

```bash
uv sync
```

3. Create environment variables

Copy `.env.example` to `.env` and adjust values if needed.

4. Start PostgreSQL and pgAdmin

```bash
docker compose up -d
```

5. Initialize the database

```bash
uv run postgres-ie-similarity-search init-db
```

6. Load the dataset

```bash
uv run postgres-ie-similarity-search load-data --path ".\data\ml-arxiv-embeddings_1000.json"
```
---

## Usage

### Run tests

```bash
uv run pytest
```

### Run linting

```bash
uv run ruff check .
```

### Run a SQL file in PostgreSQL from PowerShell

```PowerShell
Get-Content .\sql\analysis\001_cs_ai_papers.sql | docker compose exec -T postgres psql -U hyper -d hyperdb
```

### Open notebooks
Launch Jupyter from the project environment and open the notebooks in `notebooks/``.

---

## Limitations
- the current project uses a sample dataset rather than the full arXiv corpus
- Stage 5 uses string matching for co-authorship and may produce false positives
- publication trend analysis is based on update_date, which may differ from original publication timing
- vector similarity results depend on the quality and consistency of the provided embeddings

## Possible Improvements
- ingest a larger or full dataset
- normalize authors into a separate relational table
- add indexed vector search strategies for larger-scale retrieval
- add a small dashboard or app for interactive exploration
- compare cosine distance and Euclidean distance more systematically

---

## License

MIT

---

## Author

**Dakouri Kobri**  
Data Science, AI/ML, & Health Science Enthusiast  

- GitHub: https://github.com/dakouri-kobri 
- LinkedIn: https://www.linkedin.com/in/dakouri-m-kobri-009192208/