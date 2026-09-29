import json
import unittest
from sentinel.analyzer import (
    analyze_text,
    split_into_paragraphs,
    split_paragraph_into_sentences,
    count_words,
    evaluate_confidence
)
from sentinel.reporter import render_json_report


class TestProseAnalyzer(unittest.TestCase):
    def test_paragraph_and_sentence_split(self):
        text = "Ini kalimat pertama. Ini kalimat kedua!\n\nDan ini paragraf baru? Tentu saja."
        paragraphs = split_into_paragraphs(text)
        self.assertEqual(len(paragraphs), 2)

        sents_p1 = split_paragraph_into_sentences(paragraphs[0])
        self.assertEqual(len(sents_p1), 2)
        self.assertEqual(sents_p1[0], "Ini kalimat pertama.")
        self.assertEqual(sents_p1[1], "Ini kalimat kedua!")

    def test_abbreviation_preservation(self):
        text = "Dr. Rostova meneliti sampel jamur dll. di laboratorium Prof. Aris."
        sents = split_paragraph_into_sentences(text)
        self.assertEqual(len(sents), 1)
        self.assertIn("Dr.", sents[0])
        self.assertIn("dll.", sents[0])

    def test_cadence_symmetry_detection(self):
        # 3 consecutive sentences with exactly 18 words each
        words_18 = " ".join([f"kata{i}" for i in range(1, 19)]) + "."
        text = f"{words_18} {words_18} {words_18}"

        res = analyze_text(text)
        self.assertEqual(len(res.cadence_symmetry_runs), 1)
        self.assertEqual(res.cadence_symmetry_runs[0]["count"], 3)
        self.assertIn(18, res.cadence_symmetry_runs[0]["lengths"])

    def test_zero_dash_editorial_linting(self):
        text_clean = "Pendekatan ini efektif, terutama di medan perang."
        text_with_em = "Pendekatan ini efektif \u2014 terutama di medan perang."
        text_with_en = "Periode 2020\u20132025 merupakan masa transisi."

        res_clean = analyze_text(text_clean)
        self.assertEqual(len(res_clean.editorial_dash_violations), 0)
        self.assertTrue(res_clean.is_zero_dash_compliant)

        res_em = analyze_text(text_with_em)
        self.assertEqual(len(res_em.editorial_dash_violations), 1)
        self.assertFalse(res_em.is_zero_dash_compliant)

        res_en = analyze_text(text_with_en)
        self.assertEqual(len(res_en.editorial_dash_violations), 1)
        self.assertFalse(res_en.is_zero_dash_compliant)

    def test_ai_lexicon_detection(self):
        text = "Di tengah pesatnya teknologi, kita perlu menyelami lanskap digital dan memperkuat fondasi krusial."
        res = analyze_text(text)
        self.assertGreaterEqual(len(res.lexicon_violations), 3)
        flagged_rules = [v.rule_name for v in res.lexicon_violations]
        self.assertTrue(any("Delve" in r or "Tell" in r for r in flagged_rules))

    def test_dialogue_extraction(self):
        text = 'Nikolai mencengkeram belati. "Jangan bergerak selangkah pun," bisiknya dingin. Ia menatap ke lorong.'
        res = analyze_text(text)
        self.assertGreater(res.dialogue_ratio, 0.0)
        self.assertIn("bisik", res.dialogue_tags)

    def test_confidence_levels(self):
        # 1. Short text: N < 6 or W < 150 -> LOW
        short_text = "Satu dua tiga. Empat lima enam. Tujuh delapan sembilan."
        res_short = analyze_text(short_text)
        self.assertEqual(res_short.confidence, "LOW")
        self.assertIn("Ukuran sampel kecil", res_short.confidence_reason)

        # 2. Medium text: 6 <= N < 15 or 150 <= W < 500 -> MEDIUM
        # 8 sentences of 25 words each = 200 words
        med_sents = [" ".join([f"kata{i}" for i in range(25)]) + "." for _ in range(8)]
        med_text = " ".join(med_sents)
        res_med = analyze_text(med_text)
        self.assertEqual(res_med.confidence, "MEDIUM")

        # 3. Long text: N >= 15 and W >= 500 -> HIGH
        # 16 sentences of 35 words each = 560 words
        long_sents = [" ".join([f"kata{i}" for i in range(35)]) + "." for _ in range(16)]
        long_text = " ".join(long_sents)
        res_long = analyze_text(long_text)
        self.assertEqual(res_long.confidence, "HIGH")

    def test_cv_metric_detection(self):
        # A coherent 7-sentence text with low CV produces anomaly without hard rejection
        sents = [
            "Kami memeriksa server utama setiap pagi hari.",
            "Layanan berjalan normal tanpa adanya gangguan sistem.",
            "Semua transaksi tercatat rapi di dalam basis data.",
            "Koneksi jaringan tetap stabil sepanjang waktu operasional.",
            "Tim pengembang terus memantau indikator kinerja perangkat.",
            "Laporan berkala dikirimkan langsung kepada kepala divisi.",
            "Sistem cadangan otomatis siap diaktifkan kapan saja."
        ]
        text = " ".join(sents)
        res = analyze_text(text)
        self.assertLess(res.burstiness_cv, 0.30)
        self.assertTrue(any("Variasi panjang kalimat rendah" in a for a in res.style_anomalies))

    def test_describe_cv(self):
        from sentinel.reporter import describe_cv
        self.assertEqual(describe_cv(0.15), "very uniform")
        self.assertEqual(describe_cv(0.35), "uniform")
        self.assertEqual(describe_cv(0.60), "varied")
        self.assertEqual(describe_cv(0.95), "highly varied")

    def test_opener_repetition_minimum_paragraph_size(self):
        # Paragraph with only 3 sentences should NOT trigger opener monotony
        short_p = "Ini kalimat pertama. Ini kalimat kedua. Ini kalimat ketiga."
        res_short = analyze_text(short_p)
        self.assertEqual(len(res_short.monotony_violations), 0)

        # Paragraph with 4 sentences where 2 start with 'ini' (50% >= 40%) should trigger
        long_p = "Ini kalimat pertama buku. Ini kalimat kedua tulisan. Mereka berjalan santai. Mereka berlari cepat."
        res_long = analyze_text(long_p)
        self.assertEqual(len(res_long.monotony_violations), 1)

    def test_lexical_density(self):
        # Text with 100 words and 2 tells -> density should be 10.0 per 500 words
        text = "Di era modern ini kita menghadapi perubahan. " + " ".join([f"kata{i}" for i in range(95)]) + "."
        res = analyze_text(text)
        self.assertGreater(res.lexical_tell_density_per_500, 0.0)

    def test_json_schema(self):
        text = "Ini adalah pengujian skema data JSON yang terstruktur dengan baik."
        res = analyze_text(text)
        json_str = render_json_report(res, "test.txt")
        parsed = json.loads(json_str)

        # Scores and pass booleans must NOT exist
        self.assertNotIn("style_naturalness_score", parsed)
        self.assertNotIn("is_passed", parsed)
        self.assertNotIn("score", parsed)
        self.assertNotIn("authenticity_score", parsed)

        # Descriptive metrics must exist
        self.assertIn("file", parsed)
        self.assertIn("confidence", parsed)
        self.assertIn("confidence_reason", parsed)
        self.assertIn("metrics", parsed)
        self.assertIn("word_count", parsed["metrics"])
        self.assertIn("sentence_count", parsed["metrics"])
        self.assertIn("burstiness_cv", parsed["metrics"])
        self.assertIn("cv_description", parsed["metrics"])
        self.assertIn("style_anomalies", parsed)
        self.assertIn("editorial_violations", parsed)

    def test_deterministic_output(self):
        text = "Kalimat pertama pengujian. Kalimat kedua pengujian yang lebih panjang. Kalimat ketiga."
        res1 = analyze_text(text)
        res2 = analyze_text(text)
        self.assertEqual(res1.burstiness_cv, res2.burstiness_cv)
        self.assertEqual(res1.confidence, res2.confidence)
        self.assertEqual(res1.style_anomalies, res2.style_anomalies)


if __name__ == "__main__":
    unittest.main()
