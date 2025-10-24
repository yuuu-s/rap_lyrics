from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional

import typer

from .config import Settings
from .logging_setup import setup_logging
from .io_utils import read_lines
from .fetch_names import fetch_and_save_names
from .download_lyrics import download_for_artists
from .processing import process_lyrics_dir

app = typer.Typer(add_completion=False, help="Lyrics pipeline CLI")

@app.callback()
def main(verbose: bool = typer.Option(False, "-v", help="Verbose logging")) -> None:
    setup_logging(logging.DEBUG if verbose else logging.INFO)

@app.command("fetch-names")
def fetch_names(
    url: Optional[str] = typer.Option(None, help="Override Ranker URL"),
):
    s = Settings()
    if url:
        s.ranker_url = url
    out_path = s.raw_dir / "rapper_names.txt"
    fetch_and_save_names(s, out_path)

@app.command("download")
def download(
    limit_artists: int = typer.Option(150, help="How many artists from rapper_names.txt"),
    max_songs: int = typer.Option(100, help="Max songs to fetch per artist"),
    offset: int = typer.Option(0, help="Start from index N in the names list"),
):
    s = Settings()
    names_path = s.raw_dir / "rapper_names.txt"
    names = read_lines(names_path)
    if not names:
        raise typer.Exit(f"No names found at {names_path}. Run 'lyrics-pipeline fetch-names' or add a file there.")
    artists = names[offset: offset + limit_artists]
    download_for_artists(s, artists, s.lyrics_json_dir, max_songs_per_artist=max_songs)

@app.command("process")
def process() -> None:
    s = Settings()
    out_jsonl = s.processed_dir / "cleaned_lyrics.jsonl"
    process_lyrics_dir(s.lyrics_json_dir, out_jsonl)

@app.command("run")
def run(
    limit_artists: int = typer.Option(150, help="How many artists to download"),
    max_songs: int = typer.Option(100, help="Max songs per artist"),
):
    s = Settings()
    fetch_and_save_names(s, s.raw_dir / "rapper_names.txt")
    from_path = s.raw_dir / "rapper_names.txt"
    from .io_utils import read_lines as _read
    artists = _read(from_path)[:limit_artists]
    download_for_artists(s, artists, s.lyrics_json_dir, max_songs_per_artist=max_songs)
    process_lyrics_dir(s.lyrics_json_dir, s.processed_dir / "cleaned_lyrics.jsonl")
