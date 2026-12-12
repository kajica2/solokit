"""Regression tests for setup and installed assets."""
from pathlib import Path
from unittest.mock import patch

import pytest
from click.testing import CliRunner
from fastapi.testclient import TestClient

from solokit.api.server import _config_path, create_app
from solokit.cli_download import download_corpora
from solokit.corpora import OmnibookCorpus, WJAZDCorpus
from solokit.corpora.base import CorpusError
from solokit.data import default_data_dir


def test_data_directory_defaults_to_cwd(monkeypatch, tmp_path):
    monkeypatch.delenv("SOLOKIT_DATA_DIR", raising=False)
    monkeypatch.chdir(tmp_path)
    assert default_data_dir() == tmp_path / "data"


def test_download_and_loaders_share_directory(monkeypatch, tmp_path):
    monkeypatch.setenv("SOLOKIT_DATA_DIR", str(tmp_path))
    assert default_data_dir() == tmp_path
    with patch("solokit.cli_download.download_all", return_value={}) as download:
        result = CliRunner().invoke(download_corpora)
        assert result.exit_code == 0, result.output
        assert download.call_args.args[0] == tmp_path
    with pytest.raises(CorpusError) as wj:
        WJAZDCorpus()
    assert str(tmp_path / "wjazzd.db") in str(wj.value)
    with pytest.raises(CorpusError) as omni:
        OmnibookCorpus()
    assert str(tmp_path / "omnibook") in str(omni.value)


def test_feature_config_path_is_restricted():
    assert Path(_config_path("basic")).is_file()
    assert _config_path("../features/basic") is None
    assert _config_path("/tmp/basic") is None


def test_frontend_assets_available():
    with TestClient(create_app()) as client:
        assert client.get("/").status_code == 200
        assert client.get("/static/js/app.js").status_code == 200
        assert client.get("/static/css/styles.css").status_code == 200
