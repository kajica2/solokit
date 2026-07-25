# Pattern search

solokit searches for melodic patterns using the same family of algorithms as
[Dig That Lick!](https://dig-that-lick.hfm-weimar.de/): extract every n-gram from the corpus,
transform it (intervals, pitches, fuzzy intervals, chord-scale pitch class), and look for
nearest neighbours in the resulting vector space.

## Pattern syntax

Patterns are lists of integers. The integers' meaning depends on the **transformation**:

| Transformation | What the integer means | Example pattern | Example match |
|---|---|---|---|
| `pitch` | MIDI pitch (0–127) | `60 62 64 65 67` | any C-D-E-F-G run |
| `interval` | semitones from previous note | `-1 -1 4 -5 -2` | a minor-3rd followed by a major-6th up |
| `fuzzyinterval` | quantised interval (octave-folded) | `2 2 -3 2 2` | approximate whole-tone motion |
| `cdpcx` | chord-scale pitch class (set-class distance to nearest chord tone) | `0 0 1 0 0` | mostly on-tonic phrase |

**Default is `interval`** because it matches across keys — `-1 -1 4 -5 -2` is the same
shape whether it starts on C or F#.

## CLI

```bash
# Interval search (default)
solokit search --pattern '-1 -1 4 -5 -2' --corpus wjazzd

# Pitch search (exact MIDI note sequence)
solokit search --pattern '60 62 64 65 67' --transformation pitch --corpus wjazzd

# Chord-scale pitch class, lower threshold
solokit search --pattern '0 0 1 0 0' --transformation cdpcx --min-similarity 0.6

# Remote DTL
solokit search --pattern '-1 -1 4 -5 -2' --corpus dtl --max-results 50
```

`--min-similarity` defaults to 0.8 (pretty strict). Drop it to 0.6 for fuzzier matches; the
result count grows fast.

## Python

```python
from solokit.corpora import WJAZDCorpus

corpus = WJAZDCorpus()
matches = corpus.search(
    [-1, -1, 4, -5, -2],
    transformation="interval",
    min_similarity=0.7,
    max_length_difference=1,
    max_results=20,
)
for m in matches:
    print(f"{m.match.similarity:.2f}  {m.year}  {m.performer} - {m.title}")
```

## Phrase-level search

The default `NGramExtractor` produces a sliding window of n-grams. solokit also ships a
`PhraseNGramExtractor` that segments a solo into phrases first (using rest detection) and
emits one n-gram per phrase. This gives semantically richer matches — "which **phrase**
contains this pattern?" rather than "which 5-note **window** contains it?"

```python
from solokit.patterns.ngram import PhraseNGramExtractor
from solokit.core.segmentation import segment_by_rest

phrases = segment_by_rest(solo)
for phrase in phrases:
    extractor = PhraseNGramExtractor(phrase, n=4)
    for ngram in extractor.extract():
        # one n-gram per phrase
        ...
```

## Where it lives in the code

- `src/solokit/patterns/transformations.py` — `transform(pattern, mode)` and the four
  transformation modes.
- `src/solokit/patterns/ngram.py` — `NGramExtractor`, `PhraseNGramExtractor`.
- `src/solokit/patterns/similarity.py` — `search_patterns` (the inner-loop fuzzy matcher).
- `src/solokit/core/segmentation.py` — `segment_by_rest`, `SegmentationConfig`.
