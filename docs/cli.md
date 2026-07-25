# CLI reference

solokit exposes a [Click](https://click.palletsprojects.com/) CLI. Run `solokit --help` to see
the live version; this page is the v0.2.0 reference.

## `solokit search`

Search a corpus for a pattern.

```bash
solokit search --pattern '-1 -1 4 -5 -2' --corpus wjazzd
solokit search --pattern '60 62 64 65 67' --transformation pitch --corpus omnibook
```

| Option | Default | Choices | Meaning |
|---|---|---|---|
| `--pattern, -p` | *(required)* | any string | space- or comma-separated integers |
| `--transformation, -t` | `interval` | `pitch`, `interval`, `fuzzyinterval`, `cdpcx` | how to interpret the integers |
| `--corpus, -c` | `dtl` | `dtl`, `omnibook`, `wjazzd` | which corpus to search |
| `--min-similarity` | `0.8` | `0.5`–`1.0` | match quality threshold |
| `--max-length-difference` | `2` | int | how much the matched window may differ in length |
| `--max-results` | `20` | int | cap on returned matches |
| `--no-color` | `false` | flag | disable rich terminal colours |

## `solokit features`

Extract features from a transcription using a YAML config.

```bash
solokit features path/to/solo.mid --config features/basic.yaml
solokit features path/to/solo.mid --config features/contour.yaml --format json
```

| Option | Default | Meaning |
|---|---|---|
| `transcription` | *(required positional)* | path to `.mid` / `.xml` / `.musicxml` |
| `--config, -c` | `basic` | YAML config name (under `features/`) or path |
| `--format, -f` | `table` | `table`, `json` |

Bundled configs:

- `features/basic.yaml` — pitch histogram, IOI distribution, mean note duration.
- `features/contour.yaml` — melodic contour n-grams (up, down, same, large-up, large-down).
- `features/rhythm.yaml` — onset histogram, beat-strength distribution.

## `solokit transcribe`

Transcribe an audio file.

```bash
solokit transcribe path/to/solo.wav
solokit transcribe path/to/solo.wav --backend pyin --output solo.mid
solokit transcribe path/to/solo.wav --backend basic-pitch
```

| Option | Default | Choices | Meaning |
|---|---|---|---|
| `audio` | *(required positional)* | path | `.wav` / `.flac` / `.mp3` |
| `--backend, -b` | `pyin` | `pyin`, `basic-pitch` | transcription engine |
| `--output, -o` | `<input>.mid` | path | write MIDI to this path |
| `--sample-rate` | `22050` | int | downsampling rate |

## `solokit serve`

Start the FastAPI server (and frontend).

```bash
solokit serve --port 8000
solokit serve --host 0.0.0.0 --port 8000 --reload
```

| Option | Default | Meaning |
|---|---|---|
| `--host, -h` | `127.0.0.1` | bind address (use `0.0.0.0` for LAN access) |
| `--port, -p` | `8000` | TCP port |
| `--reload` | `false` | hot-reload on code change (dev only) |

## `solokit health`

Check a running server.

```bash
solokit health --server http://localhost:8000
```

## `solokit download-corpora`

Bootstrap the local corpora.

```bash
solokit download-corpora
solokit download-corpora --corpus wjazzd
solokit download-corpora --corpus omnibook
solokit download-corpora --status
solokit download-corpora --force
solokit download-corpora --data-dir /path/to/data
```

| Option | Default | Choices | Meaning |
|---|---|---|---|
| `--corpus, -c` | *(all)* | `wjazzd`, `omnibook` | limit to one corpus (repeatable) |
| `--data-dir, -d` | `./data` | path | where to put the files |
| `--force, -f` | `false` | flag | re-download even if present |
| `--status, -s` | `false` | flag | show what's already on disk; don't download |

## Global options

- `--version` — print solokit version and exit.
- `--help` — show the help for any subcommand.
