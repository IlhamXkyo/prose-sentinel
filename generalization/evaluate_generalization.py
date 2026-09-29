import json
import sys
import math
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from sentinel.analyzer import analyze_text

def run_generalization_eval():
    samples_dir = Path("generalization/samples")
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
            "genre": meta.get("genre", "unknown"),
            "source": meta.get("source", ""),
            "author": meta.get("author", ""),
            "year": meta.get("year", 0),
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
    results_path = Path("generalization/results.json")
    results_path.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Results saved to {results_path}")

    # Compute Statistics
    scores = [r["score"] for r in results]
    scores_sorted = sorted(scores)
    mean_score = sum(scores) / len(scores)
    median_score = scores_sorted[len(scores)//2] if len(scores) % 2 != 0 else (scores_sorted[len(scores)//2 - 1] + scores_sorted[len(scores)//2]) / 2.0
    min_score = min(scores)
    max_score = max(scores)
    variance = sum((s - mean_score) ** 2 for s in scores) / (len(scores) - 1)
    stdev_score = math.sqrt(variance)

    print("\n=== GENERALIZATION TEST STATISTICS (20 REAL EXTERNAL HUMAN TEXTS) ===")
    print(f"Total Samples : {len(results)}")
    print(f"Mean Score    : {mean_score:.2f}")
    print(f"Median Score  : {median_score:.2f}")
    print(f"Min Score     : {min_score}")
    print(f"Max Score     : {max_score}")
    print(f"Stdev Score   : {stdev_score:.2f}")

    # Confidence breakdown
    conf_counts = {"LOW": 0, "MEDIUM": 0, "HIGH": 0}
    for r in results:
        conf_counts[r["confidence"]] += 1
    print(f"\nConfidence Breakdown: HIGH: {conf_counts['HIGH']}, MEDIUM: {conf_counts['MEDIUM']}, LOW: {conf_counts['LOW']}")

    # Genre breakdown
    genre_groups = {}
    for r in results:
        g = r["genre"]
        if g not in genre_groups:
            genre_groups[g] = []
        genre_groups[g].append(r)

    print("\n=== BREAKDOWN PER GENRE ===")
    for g, items in genre_groups.items():
        g_scores = [x["score"] for x in items]
        g_mean = sum(g_scores) / len(g_scores)
        g_cvs = [x["burstiness_cv"] for x in items]
        g_cv_mean = sum(g_cvs) / len(g_cvs)
        print(f"[{g.upper()}] (n={len(items)}) Mean Score: {g_mean:.1f}, Min: {min(g_scores)}, Max: {max(g_scores)}, Mean CV: {g_cv_mean:.3f}")

    print("\n=== SAMPLES WITH SCORE < 70 OR ANOMALIES ===")
    low_scores = [r for r in results if r["score"] < 70]
    print(f"Total samples with score < 70: {len(low_scores)} ({len(low_scores)/len(results)*100:.1f}%)")
    for r in results:
        if r["score"] < 70 or r["anomalies"]:
            print(f"- {r['id']} ({r['genre']}, {r['source']}) -> Score: {r['score']}, CV: {r['burstiness_cv']}, Conf: {r['confidence']}")
            for a in r["anomalies"]:
                print(f"    * {a}")

if __name__ == "__main__":
    run_generalization_eval()
