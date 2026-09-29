"""Unit tests for sentinel configuration, environment overrides, and TOML loading."""

import os
import unittest
from pathlib import Path
from unittest.mock import patch

from sentinel.config import Config, DEFAULT_CONFIG


class TestSentinelConfig(unittest.TestCase):
    def test_default_config_values(self):
        cfg = Config()
        self.assertEqual(cfg.cadence_zone_min, 14)
        self.assertEqual(cfg.cadence_zone_max, 24)
        self.assertEqual(cfg.exp_cv_benchmark, 0.30)
        self.assertEqual(cfg.confidence_min_words_high, 500)

    def test_env_variable_overrides(self):
        env_patches = {
            "SENTINEL_EXP_CV_BENCHMARK": "0.45",
            "SENTINEL_CADENCE_ZONE_MIN": "12",
            "SENTINEL_CONFIDENCE_HIGH_W": "600",
        }
        with patch.dict(os.environ, env_patches, clear=False):
            cfg = Config()
            self.assertAlmostEqual(cfg.exp_cv_benchmark, 0.45)
            self.assertEqual(cfg.cadence_zone_min, 12)
            self.assertEqual(cfg.confidence_min_words_high, 600)

    def test_invalid_env_variable_type_falls_back_gracefully(self):
        env_patches = {
            "SENTINEL_EXP_CV_BENCHMARK": "not_a_float",
            "SENTINEL_CADENCE_ZONE_MIN": "invalid_int",
        }
        with patch.dict(os.environ, env_patches, clear=False):
            cfg = Config()
            self.assertEqual(cfg.exp_cv_benchmark, 0.30)
            self.assertEqual(cfg.cadence_zone_min, 14)

    def test_get_method_with_default(self):
        cfg = Config()
        self.assertEqual(cfg.get("exp_cv_benchmark"), 0.30)
        self.assertEqual(cfg.get("EXP_CV_BENCHMARK"), 0.30)
        self.assertEqual(cfg.get("non_existent_key", "default_val"), "default_val")

    def test_attribute_error_on_unknown_key(self):
        cfg = Config()
        with self.assertRaises(AttributeError):
            _ = cfg.totally_unknown_setting_key


if __name__ == "__main__":
    unittest.main()
