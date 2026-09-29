"""Analyzes baseline benchmark data, calculating confusion matrix, FPR, FNR, per-rule telemetry."""

import json
from pathlib import Path
from collections import defaultdict

RESULTS_FILE = Path(__file__).resolve().parent / "results" / "baseline.json"


def analyze():
    data = json.loads(RESULTS_FILE.read_text(encoding="utf-8"))

    # Map labels to binary Ground Truth: "HUMAN" vs "AI"
    # User instruction:
    # "AI" = ai + ai_edited_human + (stylized AI)
    # "Human" = human + human_edited_ai + (stylized human)
    def get_ground_truth(item):
        label = item["label"]
        sid = item["id"]
        if label == "ai" or label == "ai_edited_human":
            return "AI"
        if label == "human" or label == "human_edited_ai":
            return "HUMAN"
        if label == "stylized":
            if "mimic_h" in sid:
                return "AI"  # AI mimicking human
            elif "mimic_ai" in sid:
                return "HUMAN"  # Human mimicking AI
        return "UNKNOWN"

    total = len(data)
    human_count = 0
    ai_count = 0

    # 1. Evaluate using system's built-in verdict (is_passed)
    # is_passed == True -> System classified as HUMAN (Accepted)
    # is_passed == False -> System classified as AI (Rejected)
    tp = 0  # GT is AI, System says AI (Rejected)
    tn = 0  # GT is Human, System says Human (Accepted)
    fp = 0  # GT is Human, System says AI (Rejected)
    fn = 0  # GT is AI, System says Human (Accepted)

    genre_stats = defaultdict(lambda: {"total": 0, "tp": 0, "tn": 0, "fp": 0, "fn": 0})
    length_stats = defaultdict(lambda: {"total": 0, "tp": 0, "tn": 0, "fp": 0, "fn": 0})

    # Rule-level tracking
    rule_stats = {
        "ZERO_DASH": {"human_triggers": 0, "ai_triggers": 0, "violating_genres": set(), "evading_samples": []},
        "CADENCE_TRAP_17_23": {"human_triggers": 0, "ai_triggers": 0, "violating_genres": set(), "evading_samples": []},
        "BURSTINESS_CV": {"human_triggers": 0, "ai_triggers": 0, "violating_genres": set(), "evading_samples": []},
        "LEXICON_TELLS": {"human_triggers": 0, "ai_triggers": 0, "violating_genres": set(), "evading_samples": []},
        "OPENER_MONOTONY": {"human_triggers": 0, "ai_triggers": 0, "violating_genres": set(), "evading_samples": []},
        "HARD_GATE_LOW_CV": {"human_triggers": 0, "ai_triggers": 0, "violating_genres": set(), "evading_samples": []},
        "HARD_GATE_LOW_SCORE": {"human_triggers": 0, "ai_triggers": 0, "violating_genres": set(), "evading_samples": []},
    }

    detailed_rows = []

    for item in data:
        gt = get_ground_truth(item)
        if gt == "HUMAN":
            human_count += 1
        elif gt == "AI":
            ai_count += 1

        is_passed = item["metrics"]["is_passed"]
        pred = "HUMAN" if is_passed else "AI"
        score = item["metrics"]["score"]
        cv = item["metrics"]["burstiness_cv"]
        wc = item["word_count"]
        genre = item["genre"]

        # Length category
        if wc < 300:
            len_cat = "<300"
        elif wc <= 1000:
            len_cat = "300-1000"
        else:
            len_cat = ">1000"

        genre_stats[genre]["total"] += 1
        length_stats[len_cat]["total"] += 1

        status = ""
        if gt == "AI" and pred == "AI":
            tp += 1
            status = "TP"
            genre_stats[genre]["tp"] += 1
            length_stats[len_cat]["tp"] += 1
        elif gt == "HUMAN" and pred == "HUMAN":
            tn += 1
            status = "TN"
            genre_stats[genre]["tn"] += 1
            length_stats[len_cat]["tn"] += 1
        elif gt == "HUMAN" and pred == "AI":
            fp += 1
            status = "FP"
            genre_stats[genre]["fp"] += 1
            length_stats[len_cat]["fp"] += 1
        elif gt == "AI" and pred == "HUMAN":
            fn += 1
            status = "FN"
            genre_stats[genre]["fn"] += 1
            length_stats[len_cat]["fn"] += 1

        # Track triggered rules per item
        trig_rules = [r["rule"] for r in item["triggered_rules"]]
        for r_entry in item["triggered_rules"]:
            rname = r_entry["rule"]
            if rname in rule_stats:
                if gt == "HUMAN":
                    rule_stats[rname]["human_triggers"] += 1
                    rule_stats[rname]["violating_genres"].add(genre)
                else:
                    rule_stats[rname]["ai_triggers"] += 1

            if rname == "BURSTINESS_CV":
                for d in r_entry["details"]:
                    if "HARD_GATE_LOW_CV" in d:
                        if gt == "HUMAN":
                            rule_stats["HARD_GATE_LOW_CV"]["human_triggers"] += 1
                        else:
                            rule_stats["HARD_GATE_LOW_CV"]["ai_triggers"] += 1

            if rname == "HARD_GATE_LOW_SCORE_REJECTION":
                if gt == "HUMAN":
                    rule_stats["HARD_GATE_LOW_SCORE"]["human_triggers"] += 1
                else:
                    rule_stats["HARD_GATE_LOW_SCORE"]["ai_triggers"] += 1

        detailed_rows.append({
            "id": item["id"],
            "gt": gt,
            "pred": pred,
            "status": status,
            "score": score,
            "cv": cv,
            "genre": genre,
            "len_cat": len_cat,
            "triggers": trig_rules
        })

    # Calculations
    fpr = fp / human_count if human_count > 0 else 0
    fnr = fn / ai_count if ai_count > 0 else 0
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
    accuracy = (tp + tn) / total if total > 0 else 0

    print("=" * 70)
    print("FASE 4: BASELINE BENCHMARK ANALYSIS REPORT")
    print("=" * 70)
    print(f"Total Samples: {total} (HUMAN: {human_count} | AI: {ai_count})")
    print("-" * 70)
    print("CONFUSION MATRIX (Using Built-In Gate: is_passed):")
    print(f"  True Positives  (AI correctly rejected)  : {tp:<3} ({tp/ai_count*100:.1f}%)")
    print(f"  True Negatives  (Human correctly accepted): {tn:<3} ({tn/human_count*100:.1f}%)")
    print(f"  False Positives (Human wrongly rejected) : {fp:<3} (FPR: {fpr*100:.1f}%)")
    print(f"  False Negatives (AI wrongly accepted)    : {fn:<3} (FNR: {fnr*100:.1f}%)")
    print("-" * 70)
    print("GLOBAL PERFORMANCE METRICS:")
    print(f"  Accuracy                : {accuracy*100:.2f}%")
    print(f"  Precision               : {precision*100:.2f}%")
    print(f"  Recall                  : {recall*100:.2f}%")
    print(f"  F1-Score                : {f1*100:.2f}%")
    print(f"  False Positive Rate (FPR): {fpr*100:.2f}%")
    print(f"  False Negative Rate (FNR): {fnr*100:.2f}%")
    print("=" * 70)

    print("\nPERFORMANCE PER GENRE:")
    print(f"{'Genre':<15} | {'Total':<5} | {'TP':<4} | {'TN':<4} | {'FP':<4} | {'FN':<4} | {'Acc':<6} | {'FPR':<6} | {'FNR':<6}")
    print("-" * 70)
    for g, st in sorted(genre_stats.items()):
        g_tot = st["total"]
        g_acc = (st["tp"] + st["tn"]) / g_tot * 100 if g_tot > 0 else 0
        g_hum = st["tn"] + st["fp"]
        g_ai = st["tp"] + st["fn"]
        g_fpr = st["fp"] / g_hum * 100 if g_hum > 0 else 0
        g_fnr = st["fn"] / g_ai * 100 if g_ai > 0 else 0
        print(f"{g:<15} | {g_tot:<5} | {st['tp']:<4} | {st['tn']:<4} | {st['fp']:<4} | {st['fn']:<4} | {g_acc:<5.1f}% | {g_fpr:<5.1f}% | {g_fnr:<5.1f}%")

    print("\nPERFORMANCE PER TEXT LENGTH:")
    print(f"{'Length Cat':<15} | {'Total':<5} | {'TP':<4} | {'TN':<4} | {'FP':<4} | {'FN':<4} | {'Acc':<6} | {'FPR':<6} | {'FNR':<6}")
    print("-" * 70)
    for lc, st in sorted(length_stats.items()):
        l_tot = st["total"]
        l_acc = (st["tp"] + st["tn"]) / l_tot * 100 if l_tot > 0 else 0
        l_hum = st["tn"] + st["fp"]
        l_ai = st["tp"] + st["fn"]
        l_fpr = st["fp"] / l_hum * 100 if l_hum > 0 else 0
        l_fnr = st["fn"] / l_ai * 100 if l_ai > 0 else 0
        print(f"{lc:<15} | {l_tot:<5} | {st['tp']:<4} | {st['tn']:<4} | {st['fp']:<4} | {st['fn']:<4} | {l_acc:<5.1f}% | {l_fpr:<5.1f}% | {l_fnr:<5.1f}%")

    print("\nRULE-BY-RULE AUDIT TELEMETRY:")
    print(f"{'Rule Name':<25} | {'Human (FP)':<10} | {'AI (TP)':<8} | {'Hit Ratio':<10} | {'Violating Human Genres'}")
    print("-" * 80)
    for rname, rst in rule_stats.items():
        h_trig = rst["human_triggers"]
        ai_trig = rst["ai_triggers"]
        ratio = f"{ai_trig}/{h_trig + ai_trig}" if (h_trig + ai_trig) > 0 else "0/0"
        v_genres = ", ".join(rst["violating_genres"]) if rst["violating_genres"] else "-"
        print(f"{rname:<25} | {h_trig:<10} | {ai_trig:<8} | {ratio:<10} | {v_genres}")

    # Check Score Threshold Sweep
    print("\nSCORE THRESHOLD SWEEP (Classifying AI if Score < Threshold):")
    print(f"{'Threshold':<10} | {'TP':<4} | {'TN':<4} | {'FP':<4} | {'FN':<4} | {'Acc':<6} | {'Precision':<10} | {'Recall':<8} | {'F1':<6}")
    print("-" * 75)
    for thresh in [60, 70, 75, 80, 85, 90, 95]:
        s_tp = sum(1 for r in detailed_rows if r["gt"] == "AI" and r["score"] < thresh)
        s_tn = sum(1 for r in detailed_rows if r["gt"] == "HUMAN" and r["score"] >= thresh)
        s_fp = sum(1 for r in detailed_rows if r["gt"] == "HUMAN" and r["score"] < thresh)
        s_fn = sum(1 for r in detailed_rows if r["gt"] == "AI" and r["score"] >= thresh)
        s_prec = s_tp / (s_tp + s_fp) if (s_tp + s_fp) > 0 else 0
        s_rec = s_tp / (s_tp + s_fn) if (s_tp + s_fn) > 0 else 0
        s_f1 = 2 * s_prec * s_rec / (s_prec + s_rec) if (s_prec + s_rec) > 0 else 0
        s_acc = (s_tp + s_tn) / total * 100
        print(f"{thresh:<10} | {s_tp:<4} | {s_tn:<4} | {s_fp:<4} | {s_fn:<4} | {s_acc:<5.1f}% | {s_prec*100:<9.1f}% | {s_rec*100:<7.1f}% | {s_f1*100:<5.1f}%")

    # Save analysis summary
    analysis_file = RESULTS_FILE.parent / "analysis_summary.json"
    summary_data = {
        "confusion_matrix": {"tp": tp, "tn": tn, "fp": fp, "fn": fn},
        "metrics": {"accuracy": accuracy, "precision": precision, "recall": recall, "f1": f1, "fpr": fpr, "fnr": fnr},
        "genre_breakdown": {g: dict(st) for g, st in genre_stats.items()},
        "length_breakdown": {lc: dict(st) for lc, st in length_stats.items()},
        "rule_telemetry": {rname: {"human_triggers": rst["human_triggers"], "ai_triggers": rst["ai_triggers"], "violating_genres": list(rst["violating_genres"])} for rname, rst in rule_stats.items()},
        "detailed_rows": detailed_rows
    }
    analysis_file.write_text(json.dumps(summary_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n[v] Full analysis summary saved to: {analysis_file}")


if __name__ == "__main__":
    analyze()
