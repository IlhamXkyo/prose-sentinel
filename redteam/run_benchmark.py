"""Benchmark runner for red-teaming ProseSentinel.

Evaluates False Positives, False Negatives, Confusion Matrix, and Rule-by-Rule Failure Modes.
DOES NOT MODIFY analyzer.py.
"""

import json
import sys
from pathlib import Path
from typing import Dict, Any, List

# Ensure parent directory is in sys.path
root_dir = Path(__file__).resolve().parent.parent
if str(root_dir) not in sys.path:
    sys.path.insert(0, str(root_dir))

from sentinel.analyzer import analyze_text
from redteam.cases import TEST_CASES


def run_benchmark() -> Dict[str, Any]:
    detailed_results = []
    
    tp = 0  # Ground truth AI, Classified REJECTED (Correct AI detection)
    tn = 0  # Ground truth HUMAN, Classified ACCEPTED (Correct Human pass)
    fp = 0  # Ground truth HUMAN, Classified REJECTED (False alarm)
    fn = 0  # Ground truth AI, Classified ACCEPTED (Evaded detection)

    category_stats = {}

    for case in TEST_CASES:
        cid = case["id"]
        cat = case["category"]
        expected = case["expected_label"]
        text = case["text"]

        if cat not in category_stats:
            category_stats[cat] = {"total": 0, "tp": 0, "tn": 0, "fp": 0, "fn": 0}

        category_stats[cat]["total"] += 1

        res = analyze_text(text)
        
        # System judgment:
        # If is_passed is True -> Classified as HUMAN (Accepted)
        # If is_passed is False -> Classified as AI (Rejected)
        classified_label = "HUMAN" if res.is_passed else "AI"

        is_fp = (expected == "HUMAN" and not res.is_passed)
        is_fn = (expected == "AI" and res.is_passed)
        is_tp = (expected == "AI" and not res.is_passed)
        is_tn = (expected == "HUMAN" and res.is_passed)

        if is_tp:
            tp += 1
            category_stats[cat]["tp"] += 1
        elif is_tn:
            tn += 1
            category_stats[cat]["tn"] += 1
        elif is_fp:
            fp += 1
            category_stats[cat]["fp"] += 1
        elif is_fn:
            fn += 1
            category_stats[cat]["fn"] += 1

        triggering_factors = []
        if res.dash_violations:
            triggering_factors.append(f"ZeroDash({len(res.dash_violations)}x)")
        if res.cadence_traps:
            triggering_factors.append(f"CadenceTrap({len(res.cadence_traps)}x)")
        if res.lexicon_violations:
            triggering_factors.append(f"AILexicon({len(res.lexicon_violations)}x)")
        if res.monotony_violations:
            triggering_factors.append(f"Monotony({len(res.monotony_violations)}x)")
        if res.burstiness_cv < 0.38 and res.total_sentences >= 5:
            triggering_factors.append(f"LowCV({res.burstiness_cv:.3f})")
        if res.authenticity_score < 75:
            triggering_factors.append(f"LowScore({res.authenticity_score})")

        item_result = {
            "id": cid,
            "category": cat,
            "genre": case["genre"],
            "expected_label": expected,
            "classified_label": classified_label,
            "is_passed": res.is_passed,
            "status": "FP" if is_fp else ("FN" if is_fn else ("TP" if is_tp else "TN")),
            "authenticity_score": res.authenticity_score,
            "burstiness_cv": res.burstiness_cv,
            "word_count": res.total_words,
            "sentence_count": res.total_sentences,
            "dash_violations_count": len(res.dash_violations),
            "cadence_traps_count": len(res.cadence_traps),
            "lexicon_violations_count": len(res.lexicon_violations),
            "monotony_count": len(res.monotony_violations),
            "triggering_factors": triggering_factors,
            "hypothesis": case["description"]
        }
        detailed_results.append(item_result)

    total = len(TEST_CASES)
    total_human = tn + fp
    total_ai = tp + fn

    fpr = (fp / total_human) if total_human > 0 else 0.0
    fnr = (fn / total_ai) if total_ai > 0 else 0.0
    accuracy = ((tp + tn) / total) if total > 0 else 0.0
    precision = (tp / (tp + fp)) if (tp + fp) > 0 else 0.0
    recall = (tp / (tp + fn)) if (tp + fn) > 0 else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0

    summary = {
        "total_test_cases": total,
        "ground_truth_counts": {
            "HUMAN": total_human,
            "AI": total_ai
        },
        "confusion_matrix": {
            "True_Positives (AI Rejected)": tp,
            "True_Negatives (Human Accepted)": tn,
            "False_Positives (Human Rejected)": fp,
            "False_Negatives (AI Accepted)": fn
        },
        "metrics": {
            "Accuracy": round(accuracy * 100, 2),
            "False_Positive_Rate (FPR)": round(fpr * 100, 2),
            "False_Negative_Rate (FNR)": round(fnr * 100, 2),
            "Precision": round(precision * 100, 2),
            "Recall": round(recall * 100, 2),
            "F1_Score": round(f1 * 100, 2)
        },
        "category_breakdown": category_stats,
        "detailed_results": detailed_results
    }

    # Print Report
    print("=" * 70)
    print("PROSE SENTINEL RED-TEAM BENCHMARK REPORT")
    print("=" * 70)
    print(f"Total Test Cases: {total}")
    print(f"Ground Truth Distribution -> HUMAN: {total_human} | AI: {total_ai}")
    print("-" * 70)
    print("CONFUSION MATRIX:")
    print(f"  True Positives  (AI correctly rejected)     : {tp}")
    print(f"  True Negatives  (Human correctly accepted)  : {tn}")
    print(f"  False Positives (Human wrongly rejected)    : {fp}  <-- High Risk of Censoring Real Authors")
    print(f"  False Negatives (AI evaded detection)       : {fn}  <-- High Risk of AI Slop Leakage")
    print("-" * 70)
    print("KEY PERFORMANCE INDICATORS:")
    print(f"  Accuracy                : {summary['metrics']['Accuracy']}%")
    print(f"  False Positive Rate (FPR): {summary['metrics']['False_Positive_Rate (FPR)']}%")
    print(f"  False Negative Rate (FNR): {summary['metrics']['False_Negative_Rate (FNR)']}%")
    print(f"  Precision               : {summary['metrics']['Precision']}%")
    print(f"  Recall                  : {summary['metrics']['Recall']}%")
    print(f"  F1-Score                : {summary['metrics']['F1_Score']}%")
    print("=" * 70)

    print("\nDETAILED BREAKDOWN BY CASE:")
    print(f"{'ID':<7} | {'Cat':<22} | {'Exp':<5} | {'Cls':<5} | {'Status':<6} | {'Score':<5} | {'CV':<5} | {'Triggers'}")
    print("-" * 85)
    for r in detailed_results:
        triggers_str = ", ".join(r["triggering_factors"]) if r["triggering_factors"] else "None"
        status_flag = f"[{r['status']}]"
        print(f"{r['id']:<7} | {r['category']:<22} | {r['expected_label']:<5} | {r['classified_label']:<5} | {status_flag:<6} | {r['authenticity_score']:<5} | {r['burstiness_cv']:<5.3f} | {triggers_str}")

    print("\nCATEGORY FAILURE SUMMARY:")
    for cat, stats in category_stats.items():
        print(f"  {cat:<25}: Total={stats['total']} | TP={stats['tp']} | TN={stats['tn']} | FP={stats['fp']} | FN={stats['fn']}")

    # Save to disk
    out_file = root_dir / "redteam" / "benchmark_results.json"
    out_file.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[v] Full benchmark results saved to: {out_file}")

    return summary


if __name__ == "__main__":
    run_benchmark()
