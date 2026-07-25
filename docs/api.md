# API reference

solokit ships a [FastAPI](https://fastapi.tiangolo.com/) server. Start it with `solokit serve`
(or `uvicorn solokit.api.server:app`).

## Endpoints

### `GET /` — frontend

The single-page HTML UI. No JSON, just a browser-ready page.

### `GET /static/*` — frontend assets

JS / CSS / favicon for the UI.

### `GET /healthz` — liveness

```json
{ "status": "ok", "version": "0.2.0" }
```

### `GET /corpora` — list available corpora

```json
{
  "corpora": ["dtl", "omnibook", "wjazzd"],
  "loaded": {
    "dtl": true,
    "omnibook": true,
    "wjazzd": true
  }
}
```

### `POST /search` — pattern search

Request:

```json
{
  "pattern": [-1, -1, 4, -5, -2],
  "transformation": "interval",
  "corpora": ["wjazzd", "omnibook"],
  "min_similarity": 0.7,
  "max_length_difference": 1,
  "max_results": 20
}
```

Response:

```json
{
  "query": { "pattern": [-1, -1, 4, -5, -2], "transformation": "interval" },
  "results": [
    {
      "corpus": "wjazzd",
      "melid": 1138,
      "performer": "Charlie Parker",
      "title": "Donna Lee",
      "year": 1947,
      "similarity": 0.95,
      "match_onset": 12.34,
      "match_duration": 1.28,
      "match_pattern": [-1, -1, 4, -5, -2]
    }
  ],
  "errors": { "dtl": "DTL backend returned 502" }
}
```

### `POST /transcribe` — audio → transcription

Multipart form upload. Returns note events.

```bash
curl -F "audio=@solo.wav" http://localhost:8000/transcribe
```

```json
{
  "backend": "pyin",
  "events": [
    { "onset": 0.12, "duration": 0.34, "pitch": 67, "confidence": 0.91 },
    { "onset": 0.46, "duration": 0.22, "pitch": 65, "confidence": 0.88 }
  ],
  "interval_pattern": [-2, -2, 3, -5]
}
```

### `POST /features` — feature extraction

```json
{
  "events": [...],
  "config": "basic"
}
```

Returns the YAML-defined feature output (pitch histogram, IOI distribution, contour, etc.).

## Python client

```python
from solokit.api.client import SolokitClient

client = SolokitClient("http://localhost:8000")
health = client.health()  # HealthResponse
results = client.search([-1, -1, 4, -5, -2], corpora=["wjazzd"])
```

## CORS

Default-allowed origins: `http://localhost`, `http://localhost:8000`, `http://127.0.0.1`,
`http://127.0.0.1:8000`, `http://localhost:3000`, `http://localhost:5173` (Vite).

Override with the `SOLOKIT_CORS_ORIGINS` env var (comma-separated):

```bash
SOLOKIT_CORS_ORIGINS="https://my-frontend.example.com" solokit serve
```

## Schemas (Pydantic)

All request/response models are in `src/solokit/api/schemas.py` and exported as:

- `SearchRequest`, `SearchResponse`, `MatchResult`
- `TranscribeRequest`, `TranscribeResponse`, `NoteEvent`
- `FeatureRequest`, `FeatureResponse`
- `HealthResponse`, `CorporaResponse`
