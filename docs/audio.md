# Audio transcription

solokit can turn a `.wav` of a jazz solo into a list of `NoteEvent`s (onset, duration,
pitch) and feed them straight into the pattern search pipeline.

!!! note "Audio is optional"
    `pip install -e ".[audio]"` to enable. Without it, you can still search pre-transcribed
    corpora (WJAZD, Omnibook, DTL).

## Quick start

```bash
solokit transcribe path/to/solo.wav
# → writes solo.mid + interval pattern to stdout
```

```python
from solokit.audio import transcribe

events = transcribe("path/to/solo.wav", backend="pyin")
for e in events:
    print(f"{e.onset:7.3f}  +{e.duration:5.3f}  pitch={e.pitch}  conf={e.confidence:.2f}")
```

## Backends

| Backend | Library | Polyphonic | Best for | Default? |
|---|---|---|---|---|
| `pyin` | `librosa.pyin` | No | Monophonic jazz solos (sax, trumpet, vocal) | ✓ |
| `basic-pitch` | Spotify basic-pitch (ONNX) | Yes | Polyphonic content, chordal instruments | |

### pYIN (recommended for jazz)

[pYIN](https://www.eecs.qmul.ac.uk/~markp/2014/PintoHuaLiBattenbergPedersen2014-YIN.pdf)
is a probabilistic variant of the YIN pitch estimator. It returns per-frame (a) pitch,
(b) voiced probability, and (c) pitch confidence. We:

1. Frame-by-frame F0 estimation at 100 fps.
2. Drop frames with `voiced_prob < 0.1` (unvoiced = silence).
3. Convert F0 → MIDI pitch (`int(round(librosa.hz_to_midi(f0)))`).
4. Merge consecutive frames with the **same** pitch into a single note (so a held
   quarter-note becomes one event, not ten frames).
5. Drop notes shorter than 50 ms (chatter / breath noise).

**Why pYIN for jazz:** jazz solos are essentially monophonic. The polyphonic machinery in
`basic-pitch` often hallucinates harmonics or breaks a single tenor-sax line into
multiple parallel voices. pYIN, trained on monophonic data, gets the line right.

### basic-pitch (Spotify, ONNX)

[Spotify basic-pitch](https://github.com/spotify/basic-pitch) is a lightweight CNN
(converted to ONNX) trained on polyphonic music. It predicts (a) note onset, (b) note
frame, (c) pitch contour per frame, then a chromatic pitch-class filterbank combines
them into polyphonic note events.

**When to use it:** chordal content (piano, guitar comping), dense ensemble solos,
anything where you actually want multiple notes at once. **Not** recommended for
monophonic jazz lines — the polyphonic assumption bleeds.

!!! warning "TF SavedModel vs ONNX"
    basic-pitch 0.3+ ships an ONNX model that sidesteps the TensorFlow 2.16 SavedModel
    breakage. solokit pins `basic-pitch>=0.3` and uses the ONNX path.

## Tuning & loudness

Once you have note events, `solokit.audio` can compute per-note:

- **Tuning deviation** (cents from A=440) — given the score MIDI, estimate how far the
  player's pitch drifts from the notated pitch.
- **F0 contour** — the raw F0 trajectory inside the note (vibrato depth, pitch bend).
- **Loudness** (dB above threshold) — `librosa.feature.rms`.

```python
from solokit.audio import analyze_score_audio

result = analyze_score_audio(
    solo=solo,
    audio_path="path/to/solo.wav",
    sample_rate=22050,
)
for note in result.notes:
    print(f"{note.pitch}  tuning={note.tuning_cents:+.1f}c  loudness={note.loudness_db:.1f}dB")
```

Ported from `pymus/sisa` (the score-informed solo analysis module of the original
Jazzomat stack).

## Pipeline: audio → search

The killer loop is:

```bash
# 1. Drop a wav in
solokit transcribe my_solo.wav --backend pyin > my_solo.txt

# 2. Read off the interval pattern
# → -1 -1 4 -5 -2

# 3. Search for it
solokit search --pattern '-1 -1 4 -5 -2' --corpus wjazzd
```

The web UI does this in one click — drag a `.wav` into the "Drop a solo" panel, the
transcription appears as note chips, the interval pattern is auto-extracted, and
"Use in search" takes you to the results page.
