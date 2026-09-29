"""Unit tests for error handling, binary detection, edge cases, and public API."""

import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from sentinel import analyze, fix, report
from sentinel.cli import (
    is_binary_file,
    read_file_safely,
    main,
    SentinelArgumentParser,
)


class TestErrorHandlingAndSafety(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_dir = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_missing_file_returns_error_string(self):
        missing = self.test_dir / "does_not_exist.txt"
        content, err = read_file_safely(missing)
        self.assertEqual(content, "")
        self.assertIsNotNone(err)
        self.assertIn("File not found", err)

    def test_binary_file_detection(self):
        bin_file = self.test_dir / "sample.bin"
        bin_file.write_bytes(b"ELF\x00\x01\x02binarydata\x00\x00")
        self.assertTrue(is_binary_file(bin_file))

        content, err = read_file_safely(bin_file)
        self.assertEqual(content, "")
        self.assertIsNotNone(err)
        self.assertIn("Cannot process binary file", err)

    def test_utf8_with_bom_handling(self):
        bom_file = self.test_dir / "bom.txt"
        bom_file.write_bytes(b"\xef\xbb\xbfKalimat pembuka dengan BOM.")
        content, err = read_file_safely(bom_file)
        self.assertIsNone(err)
        self.assertEqual(content, "Kalimat pembuka dengan BOM.")

    def test_latin1_fallback_encoding(self):
        latin_file = self.test_dir / "latin1.txt"
        latin_file.write_bytes("Teks berbahasa Spanyol: café y mañana".encode("latin-1"))
        content, err = read_file_safely(latin_file)
        self.assertIsNone(err)
        self.assertIn("café", content)

    def test_file_size_limit_exceeded(self):
        huge_file = self.test_dir / "huge.txt"
        huge_file.write_text("dummy", encoding="utf-8")
        # Mock settings max_file_size_bytes to be smaller than file
        with patch("sentinel.cli.settings.max_file_size_bytes", 2):
            content, err = read_file_safely(huge_file)
            self.assertEqual(content, "")
            self.assertIsNotNone(err)
            self.assertIn("exceeds maximum size limit", err)

    def test_public_api_empty_text(self):
        data = analyze("")
        self.assertEqual(data["summary_verdict"], "EMPTY")
        self.assertEqual(data["metrics"]["word_count"], 0)
        self.assertEqual(data["metrics"]["sentence_count"], 0)

    def test_public_api_fix_and_report(self):
        raw = "Klausa pertama — klausa kedua."
        fixed = fix(raw)
        self.assertNotIn("—", fixed)

        data = analyze(fixed)
        rendered = report(data, color=False)
        self.assertIsInstance(rendered, str)
        self.assertIn("Metrics:", rendered)
        self.assertIn("Confidence:", rendered)

    def test_cli_exit_code_invalid_argument(self):
        test_args = ["sentinel", "--invalid-argument-xyz"]
        with patch.object(sys, "argv", test_args):
            with self.assertRaises(SystemExit) as cm:
                main()
            self.assertEqual(cm.exception.code, 2)

    def test_cli_exit_code_missing_positional_file(self):
        missing_path = str(self.test_dir / "definitely_not_here.txt")
        test_args = ["sentinel", missing_path]
        with patch.object(sys, "argv", test_args):
            exit_code = main()
            self.assertEqual(exit_code, 2)

    def test_cli_exit_code_no_args_shows_help_code_2(self):
        test_args = ["sentinel"]
        with patch.object(sys, "argv", test_args):
            exit_code = main()
            self.assertEqual(exit_code, 2)

    def test_cli_stdin_flag_processing(self):
        input_prose = "Ini adalah sebuah contoh kalimat input dari pipa stdin."
        test_args = ["sentinel", "--stdin", "--json"]
        with patch.object(sys, "argv", test_args):
            with patch("sys.stdin", io.StringIO(input_prose)):
                with patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
                    exit_code = main()
                    self.assertEqual(exit_code, 0)
                    out = mock_stdout.getvalue()
                    parsed = json.loads(out)
                    self.assertEqual(parsed["file"], "<stdin>")
                    self.assertEqual(parsed["metrics"]["word_count"], 9)
                    self.assertIn("cv_description", parsed["metrics"])


if __name__ == "__main__":
    unittest.main()
