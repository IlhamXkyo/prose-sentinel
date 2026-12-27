import subprocess
import sys
import unittest
from pathlib import Path


class TestProseCLI(unittest.TestCase):
    def setUp(self):
        self.scratch_dir = Path(__file__).resolve().parent.parent
        self.cli_py = self.scratch_dir / "sentinel" / "cli.py"
        self.sample_bad = self.scratch_dir / "tests" / "sample_bad.txt"
        self.sample_good = self.scratch_dir / "tests" / "sample_good.txt"

        self.sample_bad.write_text(
            "Di tengah pesatnya lanskap digital, kita perlu menyelami fondasi krusial — ini luar biasa.\n"
            "Satu dua tiga empat lima enam tujuh delapan sembilan sepuluh sebelas dua belas tiga belas empat belas lima belas enam belas tujuh belas.\n"
            "Satu dua tiga empat lima enam tujuh delapan sembilan sepuluh sebelas dua belas tiga belas empat belas lima belas enam belas tujuh belas.\n"
            "Satu dua tiga empat lima enam tujuh delapan sembilan sepuluh sebelas dua belas tiga belas empat belas lima belas enam belas tujuh belas.\n",
            encoding="utf-8"
        )

        self.sample_good.write_text(
            "Sensasi pertama bukanlah cahaya. Sensasi pertama adalah paru-paru yang dipaksa meregang oleh cairan kental berbau karat dan belerang.\n\n"
            "Dua jari berkulit kasar mencengkeram rahang bawahku, menarik paksa kepalaku keluar dari liang daging yang menjepit. Rasa dingin seketika menyengat batok kepalaku yang lunak.\n\n"
            "\"Bernapas, bangkai kecil. Jangan buang waktu kami.\"\n",
            encoding="utf-8"
        )

    def tearDown(self):
        if self.sample_bad.exists():
            self.sample_bad.unlink()
        if self.sample_good.exists():
            self.sample_good.unlink()

    def test_cli_audit_json(self):
        cmd = [sys.executable, "-m", "sentinel", str(self.sample_bad), "--json", "--no-color"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertIn('"burstiness_cv"', proc.stdout.lower())
        self.assertNotIn('"style_naturalness_score"', proc.stdout.lower())
        self.assertNotIn('"is_passed"', proc.stdout.lower())

    def test_cli_terminal_descriptive_metrics(self):
        cmd = [sys.executable, "-m", "sentinel", str(self.sample_good), "--no-color"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertIn("File:", proc.stdout)
        self.assertIn("Confidence:", proc.stdout)
        self.assertIn("Metrics:", proc.stdout)
        self.assertIn("- Words:", proc.stdout)
        self.assertIn("- Sentences:", proc.stdout)
        self.assertIn("- CV:", proc.stdout)
        self.assertIn("Anomalies:", proc.stdout)
        self.assertIn("Editorial:", proc.stdout)
        self.assertNotIn("/100", proc.stdout)

    def test_cli_fix_mode(self):
        fixed_out = self.scratch_dir / "tests" / "sample_repaired.txt"
        cmd = [sys.executable, "-m", "sentinel", str(self.sample_bad), "--fix", "-o", str(fixed_out), "--no-color"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertTrue(fixed_out.exists())
        content = fixed_out.read_text(encoding="utf-8")
        self.assertNotIn("\u2014", content)
        if fixed_out.exists():
            fixed_out.unlink()

    def test_cli_quiet_mode(self):
        cmd = [sys.executable, "-m", "sentinel", str(self.sample_good), "-q"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertNotIn("/100", proc.stdout)
        self.assertIn("CV:", proc.stdout)
        self.assertIn(str(self.sample_good), proc.stdout)
        # Quiet output should be concise (1 line per file)
        self.assertEqual(len(proc.stdout.strip().splitlines()), 1)

    def test_cli_batch_progress_stderr(self):
        cmd = [sys.executable, "-m", "sentinel", str(self.sample_bad), str(self.sample_good)]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Analyzing 2 files...", proc.stderr)
        self.assertIn("[1/2]", proc.stderr)
        self.assertIn("[2/2]", proc.stderr)
        self.assertIn("Done: 2/2", proc.stderr)

    def test_cli_batch_progress_suppressed_by_quiet(self):
        cmd = [sys.executable, "-m", "sentinel", str(self.sample_bad), str(self.sample_good), "-q"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertNotIn("Analyzing", proc.stderr)
        self.assertNotIn("Done:", proc.stderr)
        lines = proc.stdout.strip().splitlines()
        self.assertEqual(len(lines), 2)

    def test_cli_batch_progress_suppressed_by_json(self):
        cmd = [sys.executable, "-m", "sentinel", str(self.sample_bad), str(self.sample_good), "--json"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertNotIn("Analyzing", proc.stderr)
        self.assertNotIn("Done:", proc.stderr)

    def test_cli_no_color_flag(self):
        cmd = [sys.executable, "-m", "sentinel", str(self.sample_good), "--no-color"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertNotIn("\x1b[", proc.stdout)

    def test_cli_fix_stdout_flag(self):
        cmd = [sys.executable, "-m", "sentinel", str(self.sample_bad), "--fix", "--stdout"]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertNotIn("\u2014", proc.stdout)
        self.assertIn("pesatnya", proc.stdout)


if __name__ == "__main__":
    unittest.main()
