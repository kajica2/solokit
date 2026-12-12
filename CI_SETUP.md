# Continuous integration

The Python CI workflow is in `.github/workflows/ci.yml`. It runs on pull requests, pushes to master and manual dispatch. It uses read-only repository permissions; no secrets or write access are necessary.

- Python 3.11 and 3.12.
- Install a non-editable package with the API extra and lightweight test tools.
- Run dependency checks, offline tests and an installed-package smoke check outside the checkout.
- Audio, slow and network-marked tests and the WJAZD corpus integration suite are excluded from the lightweight CI job.

## Local verification

From the repository root:

```bash
python -m pip install -e '.[api]' pytest pytest-cov hypothesis
python -m pytest tests/ -m 'not audio and not slow and not network' --ignore=tests/test_wjazzd_corpus.py
```

For corpus integration tests, download the data separately and review its licenses:

```bash
solokit download-corpora --corpus wjazzd
python -m pytest tests/test_wjazzd_corpus.py
# Non-commercial Omnibook research only:
solokit download-corpora --corpus omnibook
python -m pytest tests/test_omnibook_corpus.py
```

For the full audio suite, install `.[audio]` as well. Browser tests use the separate `tests/e2e/run.sh` runner. The offline CI job does not certify those optional integrations.
