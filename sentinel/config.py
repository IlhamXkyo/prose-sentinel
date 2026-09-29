"""Centralized configuration, stylometric thresholds, and environment overrides.

Supports loading parameters from default constants, optional sentinel.toml,
and environment variables (prefixed with SENTINEL_).
"""

import os
import sys
from pathlib import Path
from typing import Any, Dict

# Default Stylometric & Rhythm Parameters
DEFAULT_CONFIG = {
    # Cadence symmetry & uniform runs
    "cadence_zone_min": 14,
    "cadence_zone_max": 24,
    "cadence_symmetry_diff": 2,
    "cadence_symmetry_min_run": 3,
    "cadence_long_uniform_run": 4,

    # Burstiness / Coefficient of Variation (CV)
    "exp_cv_benchmark": 0.30,
    "exp_cv_slope": 60.0,
    "exp_cv_min_sentences": 6,
    "cv_bimodal_threshold": 1.15,

    # Monotony & Opener repetition
    "min_paragraph_sents_for_monotony": 4,
    "opener_monotony_threshold": 0.40,

    # Sample size confidence levels
    "confidence_min_words_high": 500,
    "confidence_min_sents_high": 15,
    "confidence_min_words_med": 150,
    "confidence_min_sents_med": 6,

    # File size limit
    "max_file_size_bytes": 10 * 1024 * 1024,  # 10 MB limit
}


def _load_toml_file(path: Path) -> Dict[str, Any]:
    """Loads a TOML configuration file using stdlib tomllib when available."""
    if not path.is_file():
        return {}

    try:
        if sys.version_info >= (3, 11):
            import tomllib
            with open(path, "rb") as f:
                data = tomllib.load(f)
                return data.get("sentinel", data)
        else:
            # Basic fallback key=value parser for Python 3.10
            config = {}
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#") or line.startswith("["):
                        continue
                    if "=" in line:
                        k, v = line.split("=", 1)
                        k = k.strip().lower()
                        v = v.strip().strip("\"'")
                        try:
                            if "." in v:
                                config[k] = float(v)
                            else:
                                config[k] = int(v)
                        except ValueError:
                            config[k] = v
            return config
    except Exception:
        # Configuration file read errors fall back cleanly to defaults
        return {}


class Config:
    def __init__(self, config_path: Path | None = None):
        self._values: Dict[str, Any] = dict(DEFAULT_CONFIG)
        self._load(config_path)

    def _load(self, config_path: Path | None = None):
        # 1. Load from optional sentinel.toml
        search_paths = []
        if config_path:
            search_paths.append(config_path)
        search_paths.append(Path.cwd() / "sentinel.toml")
        search_paths.append(Path.home() / ".sentinel.toml")

        for p in search_paths:
            if p.is_file():
                file_cfg = _load_toml_file(p)
                for k, v in file_cfg.items():
                    k_lower = k.lower()
                    if k_lower in self._values:
                        self._values[k_lower] = v
                break

        # 2. Load from environment variable overrides
        env_mappings = {
            "SENTINEL_CADENCE_ZONE_MIN": ("cadence_zone_min", int),
            "SENTINEL_CADENCE_ZONE_MAX": ("cadence_zone_max", int),
            "SENTINEL_CADENCE_SYMMETRY_DIFF": ("cadence_symmetry_diff", int),
            "SENTINEL_CADENCE_SYMMETRY_MIN_RUN": ("cadence_symmetry_min_run", int),
            "SENTINEL_CADENCE_LONG_UNIFORM_RUN": ("cadence_long_uniform_run", int),
            "SENTINEL_EXP_CV_BENCHMARK": ("exp_cv_benchmark", float),
            "SENTINEL_EXP_CV_SLOPE": ("exp_cv_slope", float),
            "SENTINEL_EXP_CV_MIN_SENTENCES": ("exp_cv_min_sentences", int),
            "SENTINEL_CV_BIMODAL_THRESHOLD": ("cv_bimodal_threshold", float),
            "SENTINEL_MIN_PARAGRAPH_SENTS_FOR_MONOTONY": ("min_paragraph_sents_for_monotony", int),
            "SENTINEL_OPENER_MONOTONY_THRESHOLD": ("opener_monotony_threshold", float),
            "SENTINEL_CONFIDENCE_HIGH_W": ("confidence_min_words_high", int),
            "SENTINEL_CONFIDENCE_HIGH_S": ("confidence_min_sents_high", int),
            "SENTINEL_CONFIDENCE_MED_W": ("confidence_min_words_med", int),
            "SENTINEL_CONFIDENCE_MED_S": ("confidence_min_sents_med", int),
            "SENTINEL_MAX_FILE_SIZE_BYTES": ("max_file_size_bytes", int),
        }

        for env_var, (cfg_key, cast_type) in env_mappings.items():
            if env_var in os.environ:
                try:
                    self._values[cfg_key] = cast_type(os.environ[env_var])
                except (ValueError, TypeError):
                    pass

    def get(self, key: str, default: Any = None) -> Any:
        return self._values.get(key.lower(), default)

    def __getattr__(self, name: str) -> Any:
        lower = name.lower()
        if lower in self._values:
            return self._values[lower]
        raise AttributeError(f"Configuration key not found: {name}")


# Global singleton configuration instance
settings = Config()
