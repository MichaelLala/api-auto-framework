import os
import re
from pathlib import Path
from typing import Any

from pydantic import BaseModel, Field

from api_test_framework.utils.yaml_loader import load_yaml

PROJECT_ROOT = Path(__file__).resolve().parents[3]
ENV_PATTERN = re.compile(r"\$\{([A-Za-z0-9_]+)\}")


class EnvironmentSettings(BaseModel):
    name: str
    base_url: str
    timeout: float = Field(default=10, gt=0)
    headers: dict[str, str] = Field(default_factory=dict)


def load_settings(
    env: str | None = None,
    env_path: str | Path | None = None,
    headers_path: str | Path | None = None,
) -> EnvironmentSettings:
    env_config_path = Path(env_path) if env_path else PROJECT_ROOT / "config" / "env.yaml"
    headers_config_path = (
        Path(headers_path) if headers_path else PROJECT_ROOT / "config" / "headers.yaml"
    )

    env_config = load_yaml(env_config_path)
    header_config = load_yaml(headers_config_path)
    selected_env = env or str(env_config.get("default", "test"))
    environments = env_config.get("environments", {})

    if selected_env not in environments:
        available = ", ".join(sorted(environments)) or "<none>"
        raise ValueError(
            f"Unknown environment '{selected_env}'. Available environments: {available}"
        )

    selected_config = environments[selected_env]
    if not isinstance(selected_config, dict):
        raise ValueError(f"Environment '{selected_env}' must be a mapping")

    common_headers = header_config.get("common", {})
    if not isinstance(common_headers, dict):
        raise ValueError("headers.yaml key 'common' must be a mapping")

    resolved_headers = _substitute_env_vars(common_headers)

    return EnvironmentSettings(
        name=selected_env,
        base_url=str(selected_config["base_url"]),
        timeout=float(selected_config.get("timeout", 10)),
        headers={str(key): str(value) for key, value in resolved_headers.items()},
    )


def _substitute_env_vars(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: _substitute_env_vars(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_substitute_env_vars(item) for item in value]
    if not isinstance(value, str):
        return value

    def replace(match: re.Match[str]) -> str:
        env_name = match.group(1)
        if env_name not in os.environ:
            raise ValueError(f"Environment variable '{env_name}' is not set")
        return os.environ[env_name]

    return ENV_PATTERN.sub(replace, value)
