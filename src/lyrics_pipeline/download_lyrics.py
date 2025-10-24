from __future__ import annotations

import logging
import time
from pathlib import Path
from typing import Iterable, Optional

from lyricsgenius import Genius
from tqdm import tqdm

from .config import Settings

log = logging.getLogger(__name__)

def _genius_client(settings: Settings) -> Genius:
    token = settings.genius_access_token
    if not token:
        raise RuntimeError("GENIUS_ACCESS_TOKEN is not set. Put it in .env or your environment.")
    g = Genius(
        token,
        skip_non_songs=True,
        #remove_section_headers=True,
        timeout=100,
        #retries=3,
        sleep_time=1.0,
        #dverbose=False,
    )
    return g

def download_for_artists(
    settings: Settings,
    artists: Iterable[str],
    out_dir: Path,
    max_songs_per_artist: int = 100,
    pause_sec: float = 0.8,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    client = _genius_client(settings)
    for name in tqdm(list(artists), desc="Downloading artists"):
        if not name:
            continue
        try:
            artist = client.search_artist(name, max_songs=max_songs_per_artist)
        except Exception as e:
            log.warning("Failed to fetch %s: %s", name, e)
            continue
        if not artist:
            log.warning("No result for %s", name)
            continue

        payload = artist.to_dict()
        dest = out_dir / f"lyrics_{name.replace(' ', '_')}.json"
        try:
            dest.write_text(__import__('json').dumps(payload, indent=2), encoding="utf-8")
            log.info("Saved %s", dest)
        except Exception as e:
            log.error("Failed writing %s: %s", dest, e)
        time.sleep(pause_sec)
