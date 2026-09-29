import unittest
from sentinel.fixer import repair_dashes


class TestProseFixer(unittest.TestCase):
    def test_fix_spaced_dash(self):
        text = "Sistem ini kuat \u2014 terutama pada inti reaktor."
        fixed, records = repair_dashes(text)
        self.assertNotIn("\u2014", fixed)
        self.assertEqual(fixed, "Sistem ini kuat, terutama pada inti reaktor.")
        self.assertGreater(len(records), 0)

    def test_fix_paired_dash(self):
        text = "Pasukan itu \u2014 yang dipimpin Rostov \u2014 mundur ke parit."
        fixed, records = repair_dashes(text)
        self.assertNotIn("\u2014", fixed)
        self.assertEqual(fixed, "Pasukan itu (yang dipimpin Rostov) mundur ke parit.")

    def test_fix_number_range(self):
        text = "Terjadi pada rentang 2024\u20132026 di distrik timur."
        fixed, records = repair_dashes(text)
        self.assertNotIn("\u2013", fixed)
        self.assertIn("2024-2026", fixed)

    def test_fix_dialogue_cutoff(self):
        text = '"Tunggu, tapi\u2014" jeritnya sebelum pintu tertutup.'
        fixed, records = repair_dashes(text)
        self.assertNotIn("\u2014", fixed)
        self.assertIn('"Tunggu, tapi..." jeritnya', fixed)


if __name__ == "__main__":
    unittest.main()
