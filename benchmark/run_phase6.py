"""Executes Phase 6 benchmark evaluation, preserving baseline.json intact.

Generates:
- benchmark/results/phase6.json
- benchmark/results/comparison.json
Separates Core (20), Hybrid (10), and Adversarial (10) cohorts.
"""

import json
import math
import sys
from pathlib import Path
from typing import Dict, Any, List, Tuple

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from sentinel.analyzer import analyze_text

SAMPLES_DIR = ROOT_DIR / "benchmark" / "samples"
RESULTS_DIR = ROOT_DIR / "benchmark" / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

BASELINE_FILE = RESULTS_DIR / "baseline.json"
PHASE6_FILE = RESULTS_DIR / "phase6.json"
COMPARISON_FILE = RESULTS_DIR / "comparison.json"


def wilson_ci(k: int, n: int, z: float = 1.96) -> Tuple[float, float]:
    """Calculates Wilson score interval for binomial proportion with 95% confidence."""
    if n == 0:
        return 0.0, 0.0
    p = k / n
    denominator = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / denominator
    halfwidth = (z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2))) / denominator
    return max(0.0, centre - halfwidth), min(1.0, centre + halfwidth)


def get_cohort(item: Dict[str, Any]) -> str:
    label = item["label"]
    sid = item["id"]
    if label in ["human", "ai"]:
        return "CORE"
    if label in ["human_edited_ai", "ai_edited_human"]:
        return "HYBRID"
    if label == "stylized" or "mimic" in sid:
        return "ADVERSARIAL"
    return "UNKNOWN"


def run_phase6():
    meta_files = sorted(list(SAMPLES_DIR.glob("*.meta.json")))
    phase6_records = []

    for mf in meta_files:
        meta = json.loads(mf.read_text(encoding="utf-8"))
        sid = meta["id"]
        txt_path = SAMPLES_DIR / f"{sid}.txt"
        text = txt_path.read_text(encoding="utf-8")

        res = analyze_text(text)
        cohort = get_cohort(meta)

        rec = {
            "id": sid,
            "label": meta["label"],
            "cohort": cohort,
            "genre": meta["genre"],
            "word_count": res.total_words,
            "sentence_count": res.total_sentences,
            "provenance": meta["provenance"],
            "notes": meta["notes"],
            "metrics": {
                "style_naturalness_score": res.style_naturalness_score,
                "confidence": res.confidence,
                "confidence_reason": res.confidence_reason,
                "is_passed": res.is_passed,
                "summary_verdict": res.summary_verdict,
                "burstiness_cv": res.burstiness_cv,
                "mean_sentence_length": res.mean_sentence_length,
                "cadence_symmetry_runs": len(res.cadence_symmetry_runs),
                "cadence_long_runs": len(res.cadence_long_runs),
                "lexical_tell_density_per_500": res.lexical_tell_density_per_500,
                "opener_repetition_ratio": res.opener_repetition_ratio,
                "dialogue_ratio": res.dialogue_ratio,
                "distribution": res.distribution
            },
            "style_anomalies": res.style_anomalies,
            "editorial_violations": {
                "dash_count": len(res.editorial_dash_violations),
                "double_spaces": res.editorial_double_spaces,
                "is_zero_dash_compliant": res.is_zero_dash_compliant
            }
        }
        phase6_records.append(rec)

    PHASE6_FILE.write_text(json.dumps(phase6_records, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Phase 6 evaluation saved to: {PHASE6_FILE}")

    # Now compare with baseline
    baseline_records = json.loads(BASELINE_FILE.read_text(encoding="utf-8"))
    baseline_map = {d["id"]: d for d in baseline_records}

    # 1. CORE COHORT COMPARISON (10 Human vs 10 AI)
    core_samples = [d for d in phase6_records if d["cohort"] == "CORE"]
    
    # Baseline Core
    b_tp, b_tn, b_fp, b_fn = 0, 0, 0, 0
    # Phase 6 Core (predict AI if score < 70, predict Human if score >= 70)
    p_tp, p_tn, p_fp, p_fn = 0, 0, 0, 0

    failure_analysis_rows = []

    for item in phase6_records:
        sid = item["id"]
        b_item = baseline_map[sid]
        cohort = item["cohort"]
        label = item["label"]
        p_score = item["metrics"]["style_naturalness_score"]
        p_passed = item["metrics"]["is_passed"]
        b_passed = b_item["metrics"]["is_passed"]
        b_score = b_item["metrics"]["score"]
        conf = item["metrics"]["confidence"]
        anomalies = item["style_anomalies"]

        if cohort == "CORE":
            gt = "HUMAN" if label == "human" else "AI"
            # Baseline evaluation
            if gt == "AI" and not b_passed: b_tp += 1
            elif gt == "HUMAN" and b_passed: b_tn += 1
            elif gt == "HUMAN" and not b_passed: b_fp += 1
            elif gt == "AI" and b_passed: b_fn += 1

            # Phase 6 evaluation
            # If score >= 70 -> Classified Consistent (Human); if < 70 -> Classified Anomalous (AI)
            p_pred = "HUMAN" if p_passed else "AI"
            is_correct = (p_pred == gt)

            if gt == "AI" and not p_passed: p_tp += 1
            elif gt == "HUMAN" and p_passed: p_tn += 1
            elif gt == "HUMAN" and not p_passed: p_fp += 1
            elif gt == "AI" and p_passed: p_fn += 1

            reason = "Concordant"
            if not is_correct:
                if gt == "HUMAN" and not p_passed:
                    reason = f"False Positive: dock from {', '.join(anomalies)}" if anomalies else "Score below threshold"
                elif gt == "AI" and p_passed:
                    reason = "False Negative: AI produced natural variation without symmetry traps or tells"
        else:
            is_correct = None
            reason = "Non-binary cohort (Hybrid or Adversarial)"

        failure_analysis_rows.append({
            "id": sid,
            "cohort": cohort,
            "label": label,
            "baseline_score": b_score,
            "phase6_score": p_score,
            "confidence": conf,
            "baseline_passed": b_passed,
            "phase6_passed": p_passed,
            "anomalies": anomalies,
            "correct_in_core": is_correct,
            "likely_reason": reason
        })

    # Core Metrics Computation
    core_total = len(core_samples)
    core_human = sum(1 for d in core_samples if d["label"] == "human")
    core_ai = sum(1 for d in core_samples if d["label"] == "ai")

    # Baseline Core metrics
    b_acc = (b_tp + b_tn) / core_total
    b_fpr = b_fp / core_human if core_human > 0 else 0
    b_fnr = b_fn / core_ai if core_ai > 0 else 0
    b_prec = b_tp / (b_tp + b_fp) if (b_tp + b_fp) > 0 else 0
    b_rec = b_tp / (b_tp + b_fn) if (b_tp + b_fn) > 0 else 0
    b_f1 = 2 * b_prec * b_rec / (b_prec + b_rec) if (b_prec + b_rec) > 0 else 0

    # Phase 6 Core metrics
    p_acc = (p_tp + p_tn) / core_total
    p_fpr = p_fp / core_human if core_human > 0 else 0
    p_fnr = p_fn / core_ai if core_ai > 0 else 0
    p_prec = p_tp / (p_tp + p_fp) if (p_tp + p_fp) > 0 else 0
    p_rec = p_tp / (p_tp + p_fn) if (p_tp + p_fn) > 0 else 0
    p_f1 = 2 * p_prec * p_rec / (p_prec + p_rec) if (p_prec + p_rec) > 0 else 0

    acc_ci_low, acc_ci_high = wilson_ci(p_tp + p_tn, core_total)

    # 2. HYBRID COHORT METRICS
    hybrid_samples = [d for d in phase6_records if d["cohort"] == "HYBRID"]
    h_he_ai = [d for d in hybrid_samples if d["label"] == "human_edited_ai"]
    h_ai_eh = [d for d in hybrid_samples if d["label"] == "ai_edited_human"]

    # 3. ADVERSARIAL COHORT METRICS
    adv_samples = [d for d in phase6_records if d["cohort"] == "ADVERSARIAL"]
    adv_h_mimic = [d for d in adv_samples if "mimic_ai" in d["id"]]
    adv_ai_mimic = [d for d in adv_samples if "mimic_h" in d["id"]]

    comparison_summary = {
        "dataset_metadata": {
            "total_samples": len(phase6_records),
            "core_cohort_n": core_total,
            "hybrid_cohort_n": len(hybrid_samples),
            "adversarial_cohort_n": len(adv_samples),
            "sample_change_pct_impact": 100 / core_total
        },
        "baselines_reference": {
            "majority_class_baseline_accuracy": 50.0,
            "random_guess_baseline_accuracy": 50.0
        },
        "core_cohort_comparison": {
            "baseline": {
                "tp": b_tp, "tn": b_tn, "fp": b_fp, "fn": b_fn,
                "accuracy": round(b_acc * 100, 2),
                "false_positive_rate": round(b_fpr * 100, 2),
                "false_negative_rate": round(b_fnr * 100, 2),
                "precision": round(b_prec * 100, 2),
                "recall": round(b_rec * 100, 2),
                "f1_score": round(b_f1 * 100, 2)
            },
            "phase6": {
                "tp": p_tp, "tn": p_tn, "fp": p_fp, "fn": p_fn,
                "accuracy": round(p_acc * 100, 2),
                "accuracy_95_ci": [round(acc_ci_low * 100, 1), round(acc_ci_high * 100, 1)],
                "false_positive_rate": round(p_fpr * 100, 2),
                "false_negative_rate": round(p_fnr * 100, 2),
                "precision": round(p_prec * 100, 2),
                "recall": round(p_rec * 100, 2),
                "f1_score": round(p_f1 * 100, 2)
            }
        },
        "hybrid_cohort_distribution": {
            "human_edited_ai": {
                "count": len(h_he_ai),
                "mean_score": round(sum(d["metrics"]["style_naturalness_score"] for d in h_he_ai) / len(h_he_ai), 1),
                "scores": [d["metrics"]["style_naturalness_score"] for d in h_he_ai]
            },
            "ai_edited_human": {
                "count": len(h_ai_eh),
                "mean_score": round(sum(d["metrics"]["style_naturalness_score"] for d in h_ai_eh) / len(h_ai_eh), 1),
                "scores": [d["metrics"]["style_naturalness_score"] for d in h_ai_eh]
            }
        },
        "adversarial_cohort_distribution": {
            "human_mimic_ai": {
                "count": len(adv_h_mimic),
                "mean_score": round(sum(d["metrics"]["style_naturalness_score"] for d in adv_h_mimic) / len(adv_h_mimic), 1),
                "scores": [d["metrics"]["style_naturalness_score"] for d in adv_h_mimic]
            },
            "ai_mimic_human": {
                "count": len(adv_ai_mimic),
                "mean_score": round(sum(d["metrics"]["style_naturalness_score"] for d in adv_ai_mimic) / len(adv_ai_mimic), 1),
                "scores": [d["metrics"]["style_naturalness_score"] for d in adv_ai_mimic]
            }
        },
        "failure_analysis": failure_analysis_rows
    }

    COMPARISON_FILE.write_text(json.dumps(comparison_summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Comparison report saved to: {COMPARISON_FILE}")

    # Print clean terminal report
    print("\n" + "=" * 70)
    print("PHASE 6 BENCHMARK BEFORE VS AFTER REPORT")
    print("=" * 70)
    print(f"CORE COHORT (N=20: 10 Natural Human vs 10 Natural AI):")
    print(f"  Baseline Accuracy : {b_acc*100:.1f}% | FPR: {b_fpr*100:.1f}% | FNR: {b_fnr*100:.1f}% | F1: {b_f1*100:.1f}%")
    print(f"  Phase 6  Accuracy : {p_acc*100:.1f}% | FPR: {p_fpr*100:.1f}% | FNR: {p_fnr*100:.1f}% | F1: {p_f1*100:.1f}%")
    print(f"  95% Confidence Interval for Phase 6 Accuracy: [{acc_ci_low*100:.1f}%, {acc_ci_high*100:.1f}%]")
    print(f"  Majority Baseline: 50.0% | Random Baseline: 50.0%")
    print("-" * 70)
    print(f"CONFUSION MATRIX (Core Cohort):")
    print(f"  Phase 6 True Positives (AI detected as anomalous) : {p_tp}/10")
    print(f"  Phase 6 True Negatives (Human passed as consistent): {p_tn}/10")
    print(f"  Phase 6 False Positives (Human wrongly anomalous)  : {p_fp}/10 (FPR: {p_fpr*100:.1f}%)")
    print(f"  Phase 6 False Negatives (AI passed as consistent)  : {p_fn}/10 (FNR: {p_fnr*100:.1f}%)")
    print("-" * 70)
    print(f"HYBRID COHORT (Non-binary):")
    print(f"  Human-Edited AI (N=5): Mean Score = {comparison_summary['hybrid_cohort_distribution']['human_edited_ai']['mean_score']}/100")
    print(f"  AI-Edited Human (N=5): Mean Score = {comparison_summary['hybrid_cohort_distribution']['ai_edited_human']['mean_score']}/100")
    print("-" * 70)
    print(f"ADVERSARIAL COHORT (Robustness):")
    print(f"  Human-Mimic-AI (N=5): Mean Score = {comparison_summary['adversarial_cohort_distribution']['human_mimic_ai']['mean_score']}/100")
    print(f"  AI-Mimic-Human (N=5): Mean Score = {comparison_summary['adversarial_cohort_distribution']['ai_mimic_human']['mean_score']}/100")
    print("=" * 70)


if __name__ == "__main__":
    run_phase6()
