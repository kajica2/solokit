# Getting started

## Requirements

- **Python 3.11+** (3.12 also tested)
- ~60 MB free disk space for the optional local corpora
- A C compiler (for `resampy`, an indirect audio dep)

## Install

=== "Core (pattern search, CLI)"

    ```bash
    pip install -e .
    ```

=== "With audio transcription"

    ```bash
    pip install -e ".[audio]"
    ```

=== "Everything (server, viz, dev tools)"

    ```bash
    pip install -e ".[all]"
    ```

The `[audio]` extra pulls in `librosa`, `basic-pitch`, `torch`, and `soundfile`. It's heavy
(~500 MB) but optional. If you only want to search pre-transcribed corpora, skip it.

## Bootstrap local corpora

The two local corpora (WJAZD SQLite + Omnibook MusicXML) are **not** in the git repo or the
PyPI wheel — they total ~51 MB and have separate license attribution requirements. Download
them on first use:

```bash
solokit download-corpora           # both, ~51 MB
solokit download-corpora --corpus wjazzd   # just the 41 MB SQLite
solokit download-corpora --corpus omnibook # just the 10 MB Omnibook zip
solokit download-corpora --status  # show what's already on disk
solokit download-corpora --force   # re-download even if present
```

Files land in `./data/` (relative to your current working directory):

```text
data/
├── wjazzd.db                  # 41 MB, ODbL 1.0
├── omnibook/                  # 10 MB unpacked
│   ├── Anthropology.xml
│   ├── Au_Private_1.xml
│   └── … (50 files)
└── ATTRIBUTION.md
```

Each downloaded file is verified by magic bytes (SQLite header, ZIP signature) so a 404 page
or a redirect to HTML will be caught and reported.

## Run the web UI

```bash
solokit serve --port 8000
# → http://localhost:8000/
```

The server ships a single-page HTML app with:

- A **pattern search** panel — type or paste a pattern, pick corpora, set similarity / length
  tolerance, see matches in a sortable table.
- A **drop a solo** panel — upload a `.wav`, get the transcription as note chips, derive the
  interval pattern, and one-click "use in search" to chain into the corpus search.
- A live status indicator in the header showing server version + which corpora are loaded.
- Per-corpus error reporting — if DTL is down, the local corpora still return results and a
  toast tells you what failed.

CORS is permissive by default for `localhost` and `127.0.0.1` on common dev ports. Override
with the `SOLOKIT_CORS_ORIGINS` env var (comma-separated) for production.

## Run the tests

```bash
# Unit + integration (excludes e2e by default)
pytest tests/

# Run everything, including e2e Puppeteer tests
pytest tests/ --ignore=
```

The full suite runs in ~15 seconds and covers corpus loaders, transformations, search, audio
backends, and the API. 129 tests as of v0.2.0.

## Next steps

- Browse the [corpora](corpora.md) page to see what's available and their licensing.
- Read about [pattern transformations](patterns.md) — interval, pitch, fuzzy, chord-scale pitch
  class.
- Try the [audio transcription](audio.md) backends.
- Hit the [HTTP API](api.md) directly if you'd rather script it.
