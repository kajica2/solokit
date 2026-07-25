# Corpora

solokit ships with three corpora. Two are local (downloaded on first use), one is remote
(queried live against the [Dig That Lick!](https://dig-that-lick.hfm-weimar.de/) service).

## At a glance

| Corpus | Solos | Storage | License | Access |
|---|---|---|---|---|
| **WJAZD** | 456 | Local SQLite (41 MB) | [ODbL 1.0](attribution.md#weimar-jazz-database-wjazzd){ data-toc-label="WJAZD" } | `solokit download-corpora` |
| **Omnibook** | 50 | Local MusicXML (10 MB) | [CC BY-NC-SA 2.0](attribution.md#charlie-parker-omnibook) | `solokit download-corpora` |
| **DTL** | 30 000+ | Remote HTTP | (DTL terms) | automatic, requires network |

## Weimar Jazz Database (WJAZD)

The **W**eimar **J**azz **D**atabase is the research backbone of the Jazzomat project — 456
hand-transcribed monophonic jazz solos (mostly 1920s–1960s, with a few 1970s outliers) from
artists like Charlie Parker, Dizzy Gillespie, Louis Armstrong, Lester Young, Ben Webster, and
Chet Baker. Each note carries onset, duration, pitch, and (where known) expressive
information (vibrato, fall-off, smear, etc.).

- **Source:** <https://jazzomat.hfm-weimar.de/download/downloads/wjazzd.db>
- **Format:** SQLite, single table `wjazzd` with columns `(id, melid, onset, duration,
  pitch, pitch_class, dynamic, accent, slur, tie, phrase_mark, timbre)`.
- **Solos:** 456 (`SELECT COUNT(DISTINCT melid) FROM wjazzd`)
- **Events:** ~200 000 notes
- **License:** [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/) — share,
  create, adapt; attribute Jazzomat; share-alike for adaptations.

```python
from solokit.corpora import WJAZDCorpus

corpus = WJAZDCorpus()  # opens ./data/wjazzd.db (auto-resolved)
print(len(corpus.solos))  # 456
```

## Charlie Parker Omnibook

The 50 most famous Charlie Parker solos, transcribed by Charlie Parker (with help from Yale
Meier and others) and published in the 1978 *Charlie Parker Omnibook*. Each solo is a separate
MusicXML file with full measure, beat, and chord annotations.

- **Source:** <https://homepages.loria.fr/evincent/omnibook/omnibook_xml.zip>
- **Format:** MusicXML, one file per solo, parsed with music21.
- **Solos:** 50 (Anthropology, Au Private, Billie's Bounce, Confirmation, Donna Lee, …)
- **License:** [CC BY-NC-SA 2.0](https://creativecommons.org/licenses/by-nc-sa/2.0/) — attribution,
  non-commercial, share-alike. **This is the strictest license in the package.** If you publish
  research based on Omnibook, you must keep that license on derivatives.

```python
from solokit.corpora import OmnibookCorpus

corpus = OmnibookCorpus()  # opens ./data/omnibook/*.xml
solo = corpus.solos[0]
solo.to_music21_stream()  # full MusicXML stream, with chord symbols
```

## Dig That Lick! (DTL, remote)

[Dig That Lick!](https://dig-that-lick.hfm-weimar.de/) is the public web app built on top of
WJAZD and additional smaller corpora (EsAC, etc.). solokit can talk to its HTTP API directly
without downloading anything.

- **Source:** <https://dig-that-lick.hfm-weimar.de/>
- **Format:** JSON over HTTP, DTL's own schema (matches our `SearchRequest` 1:1).
- **Solos:** 30 000+ (DTL's full index)
- **License:** Inherits from the underlying data (ODbL for WJAZD; check DTL for others).

```python
from solokit.corpora import DTLCorpus

corpus = DTLCorpus()
matches = corpus.search([-1, -1, 4, -5, -2], transformation="interval", min_similarity=0.8)
```

!!! warning "DTL is sometimes down"
    DTL is a small research project. The service can be unresponsive (we've seen
    `JSONDecodeError` from a 502 page returned instead of JSON). solokit surfaces the error
    cleanly so the CLI / API / frontend all degrade gracefully — the local corpora keep
    working.

## When to use which

- **Prototyping / instant iteration:** WJAZD. 456 solos, all local, < 1s per query.
- **Deep dives on Parker:** Omnibook. 50 solos but every note is musically annotated with
  chords, and you get the full Music21 stream.
- **Big-corpus statistics:** DTL. 30 000+ solos, but you're at the mercy of the remote
  service.
