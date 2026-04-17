from dataclasses import dataclass
from pathlib import Path
import os

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    db_host: str = os.getenv("POSTGRES_HOST")
    db_port: int = int(os.getenv("POSTGRES_PORT"))
    db_name: str = os.getenv("POSTGRES_DB")
    db_user: str = os.getenv("POSTGRES_USER")
    db_password: str = os.getenv("POSTGRES_PASSWORD")
    dataset_path: Path = Path(
        os.getenv("DATASET_PATH")
    )


settings = Settings()