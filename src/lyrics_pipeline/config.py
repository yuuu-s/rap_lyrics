from __future__ import annotations

from pydantic_settings import BaseSettings
from pydantic import Field
from pathlib import Path

class Settings(BaseSettings):
    # Paths
    data_dir: Path = Path(__file__).resolve().parents[2] / "data"
    raw_dir: Path = data_dir / "raw"
    lyrics_json_dir: Path = raw_dir / "lyrics_json"
    interim_dir: Path = data_dir / "interim"
    processed_dir: Path = data_dir / "processed"

    # External
    genius_access_token: str = Field(default="", alias="GENIUS_ACCESS_TOKEN")
    ranker_url: str = Field(
        default="https://www.ranker.com/crowdranked-list/the-greatest-rappers-of-all-time",
        alias="RANKER_URL"
    )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
