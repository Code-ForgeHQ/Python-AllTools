"""Configuration loading from TOML and environment variables."""

from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping

from python_alltools.exceptions import ConfigurationError


@dataclass(frozen=True, slots=True)
class AppConfig:
    """Runtime configuration for a Python AllTools client."""

    log_level: str = "WARNING"
    plugin_autoload: bool = True
    request_timeout: float = 10.0
    max_response_bytes: int = 1_048_576
    workspace: Path = Path.cwd()

    def __post_init__(self) -> None:
        level = self.log_level.upper()
        if level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            raise ConfigurationError(f"Unsupported log level: {self.log_level}")
        if self.request_timeout <= 0 or self.max_response_bytes <= 0:
            raise ConfigurationError("Timeout and response-size limit must be positive")
        object.__setattr__(self, "log_level", level)
        object.__setattr__(self, "workspace", Path(self.workspace).expanduser())


def load_config(
    path: str | Path | None = None, environ: Mapping[str, str] | None = None
) -> AppConfig:
    """Load optional TOML settings and apply PYTHON_ALLTOOLS_ environment overrides."""
    values: dict[str, object] = {}
    if path is not None:
        config_path = Path(path).expanduser()
        try:
            with config_path.open("rb") as stream:
                raw = tomllib.load(stream)
        except OSError as exc:
            raise ConfigurationError(f"Cannot read config file {config_path}: {exc}") from exc
        except tomllib.TOMLDecodeError as exc:
            raise ConfigurationError(f"Invalid TOML in {config_path}: {exc}") from exc
        section = raw.get("python_alltools", {})
        if not isinstance(section, dict):
            raise ConfigurationError("'python_alltools' must be a TOML table")
        values.update(section)

    source = os.environ if environ is None else environ
    converters = {
        "log_level": str,
        "plugin_autoload": lambda value: str(value).lower() in {"1", "true", "yes", "on"},
        "request_timeout": float,
        "max_response_bytes": int,
        "workspace": Path,
    }
    for key, converter in converters.items():
        env_key = f"PYTHON_ALLTOOLS_{key.upper()}"
        if env_key in source:
            try:
                values[key] = converter(source[env_key])
            except (TypeError, ValueError) as exc:
                raise ConfigurationError(f"Invalid value for {env_key}") from exc

    unknown = set(values) - set(converters)
    if unknown:
        raise ConfigurationError(f"Unknown configuration keys: {', '.join(sorted(unknown))}")
    try:
        return AppConfig(**values)
    except (TypeError, ValueError) as exc:
        if isinstance(exc, ConfigurationError):
            raise
        raise ConfigurationError(f"Invalid configuration: {exc}") from exc
