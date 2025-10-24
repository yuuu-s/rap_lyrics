# Lyrics Pipeline

A project to:
1) fetch a ranked list of rapper names via Selenium,
2) download lyrics for each artist using the Genius API,
3) clean/process the lyrics, and
4) save JSON/JSONL outputs. (For future LLM fine-tuning project)

## Quick Start

```bash
# 1) Create virtual env (example with venv)
python -m venv .venv && source .venv/bin/activate

# 2) Install
pip install -e .

# 3) Configure environment
cp .env.example .env
# Edit .env to include your Genius token

# 4) Run pipeline (with your prefered artists/songs quantity)

lyrics-pipeline run --limit-artists 10 --max-songs 10
# Or run just one stage at a time:
lyrics-pipeline fetch-names 
lyrics-pipeline download --limit-artists 10 --max-songs 10
lyrics-pipeline process
```

## Environment

- Set `GENIUS_ACCESS_TOKEN` in `.env` (or your shell).
- To use Selenium scraping for the Ranker page, install ChromeDriver (or change the code to your driver) 

## Project Layout

```
lyrics-pipeline/
├── data/
│   ├── raw/
│   │   ├── rapper_names.txt
│   │   └── lyrics_json/
│   ├── interim/
│   └── processed/
│       └── cleaned_lyrics.jsonl
├── scripts/
│   └── run_pipeline.py
├── src/
│   └── lyrics_pipeline/
│       ├── __init__.py
│       ├── config.py
│       ├── logging_setup.py
│       ├── io_utils.py
│       ├── fetch_names.py
│       ├── download_lyrics.py
│       ├── processing.py
│       └── pipeline.py
├── tests/
│   └── test_smoke.py
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

## Notes

- If you already have a `rapper_names.txt`, put it at `data/raw/rapper_names.txt` and skip `fetch-names`.
- If you web-scrape the rapper name list from the provided URL, make sure to change “Tupac” to “2Pac” in `rapper_names.txt`, as Genius.com uses “2Pac.” Querying the API with “Tupac” will return lyrics from an imitator. (I forgot to make this change earlier.)
- The downloader saves one JSON file per artist under `data/raw/lyrics_json/`.
- The processor creates one JSONL at `data/processed/cleaned_lyrics.jsonl` with `{artist, title, year, lyrics}` per line.
