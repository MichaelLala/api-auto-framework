import os

import pytest

from api_test_framework.core.config import load_settings
from api_test_framework.utils.yaml_loader import load_yaml


def test_load_yaml_returns_mapping(tmp_path):
    config_file = tmp_path / "sample.yaml"
    config_file.write_text("name: api\nretries: 2\n", encoding="utf-8")

    assert load_yaml(config_file) == {"name": "api", "retries": 2}


def test_load_settings_selects_named_environment(tmp_path):
    env_file = tmp_path / "env.yaml"
    headers_file = tmp_path / "headers.yaml"
    env_file.write_text(
        """
default: test
environments:
  dev:
    base_url: https://dev.example.com
    timeout: 3
  test:
    base_url: https://test.example.com
    timeout: 5
""",
        encoding="utf-8",
    )
    headers_file.write_text(
        """
common:
  Accept: application/json
""",
        encoding="utf-8",
    )

    settings = load_settings(env="dev", env_path=env_file, headers_path=headers_file)

    assert settings.name == "dev"
    assert settings.base_url == "https://dev.example.com"
    assert settings.timeout == 3
    assert settings.headers == {"Accept": "application/json"}


def test_load_settings_uses_default_environment(tmp_path):
    env_file = tmp_path / "env.yaml"
    headers_file = tmp_path / "headers.yaml"
    env_file.write_text(
        """
default: test
environments:
  test:
    base_url: https://test.example.com
""",
        encoding="utf-8",
    )
    headers_file.write_text("common: {}\n", encoding="utf-8")

    settings = load_settings(env_path=env_file, headers_path=headers_file)

    assert settings.name == "test"
    assert settings.timeout == 10


def test_load_settings_rejects_missing_environment(tmp_path):
    env_file = tmp_path / "env.yaml"
    headers_file = tmp_path / "headers.yaml"
    env_file.write_text(
        """
default: test
environments:
  test:
    base_url: https://test.example.com
""",
        encoding="utf-8",
    )
    headers_file.write_text("common: {}\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Unknown environment"):
        load_settings(env="stage", env_path=env_file, headers_path=headers_file)


def test_load_settings_substitutes_environment_variables(tmp_path, monkeypatch):
    env_file = tmp_path / "env.yaml"
    headers_file = tmp_path / "headers.yaml"
    monkeypatch.setenv("API_TOKEN", "secret-token")
    env_file.write_text(
        """
default: test
environments:
  test:
    base_url: https://test.example.com
""",
        encoding="utf-8",
    )
    headers_file.write_text(
        """
common:
  Authorization: Bearer ${API_TOKEN}
""",
        encoding="utf-8",
    )

    settings = load_settings(env_path=env_file, headers_path=headers_file)

    assert settings.headers["Authorization"] == "Bearer secret-token"
