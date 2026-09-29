import json
import sys
import math
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from sentinel.analyzer import analyze_text

def run_adversarial_eval():
    samples_dir = Path("adversarial/samples")
    txt_files = sorted(samples_dir.glob("*.txt"))
    
    results = []
    
    for tf in txt_files:
        meta_file = tf.with_suffix(".meta.json")
        meta = {}
        if meta_file.exists():
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
            
        raw_text = tf.read_text(encoding="utf-8")
        res = analyze_text(raw_text)
        
        entry = {
            "id": tf.stem,
            "cohort": meta.get("cohort", "unknown"),
            "genre": meta.get("genre", "unknown"),
            "provenance": meta.get("provenance", ""),
            "word_count": res.total_words,
            "sentence_count": res.total_sentences,
            "mean_sentence_length": res.mean_sentence_length,
            "burstiness_cv": res.burstiness_cv,
            "score": res.style_naturalness_score,
            "confidence": res.confidence,
            "confidence_reason": res.confidence_reason,
            "is_passed": res.is_passed,
            "summary_verdict": res.summary_verdict,
            "anomalies": res.style_anomalies,
            "cadence_symmetry_runs": len(res.cadence_symmetry_runs),
            "cadence_long_runs": len(res.cadence_long_runs),
            "lexical_tells_count": len(res.lexicon_violations),
            "dash_violations_count": len(res.editorial_dash_violations),
            "double_spaces": res.editorial_double_spaces
        }
        results.append(entry)

    # Save detailed results
    results_path = Path("adversarial/results.json")
    results_path.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Results saved to {results_path}")

    ai_mimic = [r for r in results if r["cohort"] == "AI_MIMIC_HUMAN"]
    h_mimic = [r for r in results if r["cohort"] == "HUMAN_MIMIC_AI"]

    print("\n=== ADVERSARIAL TEST RESULTS SUMMARY ===")
    
    def print_cohort_stats(name, cohort):
        scores = [r["score"] for r in cohort]
        mean_s = sum(scores) / len(scores)
        passed = sum(1 for r in cohort if r["score"] >= 70)
        cvs = [r["burstiness_cv"] for r in cohort]
        mean_cv = sum(cvs) / len(cvs)
        print(f"\nCohort: {name} (n={len(cohort)})")
        print(f"- Mean Score : {mean_s:.2f}")
        print(f"- Min Score  : {min(scores)}, Max Score: {max(scores)}")
        print(f"- Pass Rate (Score >= 70): {passed}/{len(cohort)} ({passed/len(cohort)*100:.1f}%)")
        print(f"- Mean CV    : {mean_cv:.3f}")

    print_cohort_stats("AI_MIMIC_HUMAN (Prompted to beat detectors)", ai_mimic)
    print_cohort_stats("HUMAN_MIMIC_AI (Formulaic, uniform human prose)", h_mimic)

    print("\n=== PER-SAMPLE DETAILS: AI_MIMIC_HUMAN ===")
    for r in ai_mimic:
        print(f"- {r['id']:<32} | Score: {r['score']:>3} | CV: {r['burstiness_cv']:<5} | Anomalies: {len(r['anomalies'])}")
        for a in r["anomalies"]:
            print(f"    * {a}")

    print("\n=== PER-SAMPLE DETAILS: HUMAN_MIMIC_AI ===")
    for r in h_mimic:
        print(f"- {r['id']:<32} | Score: {r['score']:>3} | CV: {r['burstiness_cv']:<5} | Anomalies: {len(r['anomalies'])}")
        for a in r["anomalies"]:
            print(f"    * {a}")

if __name__ == "__main__":
    run_adversarial_eval()
