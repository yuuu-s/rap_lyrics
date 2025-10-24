from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from typing import Dict, Iterable, List

from .config import Settings

log = logging.getLogger(__name__)

def clean_text(text: str) -> str:
    text =  text.split('\xa0', 1)[-1]
    text =  text.split('[Intro]', 1)[-1]
    intro = '[intro]\n'
    text = intro + text
    cleaned_text = re.sub(r'\\(.)', lambda m: m.group(1) if m.group(1) in ['\'', '"'] else m.group(0), text)
    cleaned_text = cleaned_text.replace('\n', '. ')
    return text

def iter_song_records(artist_json_path: Path) -> Iterable[Dict]:
    """Yield {artist, title, lyrics} from a single Genius artist JSON file."""
    try:
        obj = json.loads(artist_json_path.read_text(encoding="utf-8"))
    except Exception as e:
        log.warning("Failed to read %s: %s", artist_json_path, e)
        return

    artist_name = obj.get("name") 
    songs = obj.get("songs") or []
    for s in songs:
        title = s.get("title") or ""
        lyrics = s.get("lyrics") or ""
        year = s['release_date_components'].get('year') if s.get('release_date_components') else "unknown"

        yield {
            "artist": artist_name,
            "title": title,
            "year": year,
            "lyrics": clean_text(lyrics),
        }

def process_lyrics_dir(in_dir: Path, out_jsonl: Path) -> int:
    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with out_jsonl.open("w", encoding="utf-8") as f:
        for p in sorted(in_dir.glob("*.json")):
            for rec in iter_song_records(p):
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                count += 1
    log.info("Wrote %d records to %s", count, out_jsonl)
    return count
