# solokit

**Pattern search and analysis toolkit for jazz solo transcriptions.**

A modernized reimagining of the [Jazzomat](https://jazzomat.hfm-weimar.de/) research stack
(MeloSpyLib / pymus), built on top of [music21](https://web.mit.edu/music21/) and compatible with
the [Dig That Lick](https://dig-that-lick.hfm-weimar.de/) pattern-search API.

## What it does

- **Pattern search** — type or extract a melodic phrase, find every historical jazz recording
  that contains a similar shape (interval, pitch, fuzzy, or chord-scale pitch class). Same
  algorithmic family as DTL.
- **Feature extraction** — YAML-driven feature machine. Define a feature (pitch histogram, IOI,
  contour) in YAML; run it over a solo.
- **Audio transcription** *(optional)* — feed in a `.wav` of a jazz solo, get back note events
  using Spotify's `basic-pitch` (polyphonic) or `librosa.pyin` (monophonic, recommended for
  jazz). Plug the result into the pattern search and you have a "drop-a-solo, see who else
  played it" loop.
- **Score-informed analysis** — given audio + a transcription, estimate tuning deviation, F0
  contour, and loudness per note. Ported from `pymus/sisa`.
- **FastAPI server** + **Click CLI** + **single-page HTML frontend**.

## Quick start

```bash
# 1. Install
pip install -e .

# 2. Bootstrap the local corpora (~51MB, downloaded from upstream)
solokit download-corpora

# 3. Search a classic bebop pattern across the local WJAZD corpus
solokit search --pattern '-1 -1 4 -5 -2' --corpus wjazzd

# 4. Or fire up the web UI
solokit serve --port 8000
# → http://localhost:8000/
```

## Five-second example (Python)

```python
from solokit.corpora import WJAZDCorpus  # local, instant

corpus = WJAZDCorpus()  # 456 solos, 200k+ events
matches = corpus.search(
    [-1, -1, 4, -5, -2],          # classic bebop motif
    transformation="interval",
    min_similarity=0.7,
    max_length_difference=1,
)
for m in matches[:10]:
    print(f"{m.match.similarity:.2f}  {m.year}  {m.performer} - {m.title}")
```

## Architecture

```text
solokit/
├── core/          # Solo, Phrase, Transcription (data model)
├── features/      # YAML-driven feature machine + individual features
├── patterns/      # NGram extraction, similarity search, transformations
├── corpora/       # Loaders for DTL (remote), Omnibook + WJAZD (local)
├── audio/         # Transcription (pYIN, basic-pitch), F0, tuning, loudness
├── api/           # FastAPI server + HTTP client
├── frontend/      # Single-page HTML UI (served at /)
└── cli.py         # Click command-line interface
```

Pipeline:

```text
audio file ─┐
            ├─→ [transcription] → NoteEvents ─┬─→ [pattern extraction] → search → matches
score MIDI ─┘                                  └─→ [feature machine]   → features
```

## Why this exists

The Jazzomat project (Pfleiderer, Frieler, Abeßer) and the Dig That Lick! web app (Abeßer et al.)
proved that jazzologists can ask novel questions of large historical corpora by searching for
exact patterns — not just abstract statistics. But the original code was a 2010s-vintage Java /
Python 2 / closed-architecture stack. **solokit** is a from-scratch Python 3.11+ port of the core
machinery, with a modern API and a single-binary install story.

## License

- **Code**: [MIT](license.md)
- **WJAZD corpus**: [ODbL 1.0](attribution.md#weimar-jazz-database-wjazzd){ data-toc-label="WJAZD" }
- **Charlie Parker Omnibook**: [CC BY-NC-SA 2.0](attribution.md#charlie-parker-omnibook)
