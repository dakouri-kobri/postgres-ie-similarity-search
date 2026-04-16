# Information Extraction & Similarity Search with PostgreSQL, PG-Vector, & Python

This project explores arXiv research papers, performing information extraction using PostgreSQL, pgvector, and Python.

---

## Overview

This project builds a reproducible data workflow for storing and exploring scientific paper metadata from arXiv. It combines structured SQL analysis with vector-ready storage for later similarity search tasks.

---

## Goals

- Set up a professional Python project with `uv`
- Run PostgreSQL with `pgvector` in Docker
- Load arXiv paper metadata into a relational/vector-ready schema
- Analyze paper categories and publication trends with SQL
- Prepare for similarity search on paper embeddings
- Document the work in a clean, reproducible repository

---

## Tech Stack

- Python
- uv
- PostgreSQL
- pgvector
- Docker / Docker Compose
- pgAdmin
- PyCharm
- pytest
- Ruff
- Jupyter Notebook

---

## Project Structure

```text
postgres-ie-similarity-search
├─ data/
├─ notebooks/
├─ sql/
├─ src/
├─ tests/
├─ .env.example
├─ .gitignore
├─ docker-compose.yml
├─ pyproject.toml
└─ README.md
```