from pathlib import Path

def project_root() -> Path:
    return Path(__file__).resolve().parents[2]

def read_sql(relative_path: str) -> str:
    return (project_root() / relative_path).read_text(encoding="utf-8")