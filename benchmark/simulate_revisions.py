"""Simulates proposed revisions on the 40 benchmark samples to evaluate before/after metrics."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "results" / "baseline.json"
data = json.load(open(DATA_FILE, encoding="utf-8"))


def simulate(cadence_tolerance=1, min_sentences_for_cv=6, score_cutoff=70, dash_penalty=5):
    tp, tn, fp, fn = 0, 0, 0, 0
    
    for item in data:
        # Ground truth
        label = item["label"]
        sid = item["id"]
        if label in ["ai", "ai_edited_human"] or "mimic_h" in sid:
            gt = "AI"
        else:
            gt = "HUMAN"

        # Simulate new scoring
        lengths = [item["metrics"]["distribution"][k] for k in item["metrics"]["distribution"]]
        total_sents = item["sentence_count"]
        cv = item["metrics"]["burstiness_cv"]
        
        # 1. Dash penalty: non-binary, -5 per dash capped at 15
        dash_count = 0
        for r in item["triggered_rules"]:
            if r["rule"] == "ZERO_DASH":
                dash_count = r["count"]
        sim_dash_penalty = min(15, dash_count * dash_penalty)

        # 2. Cadence trap: only if tight symmetry or run >= 4
        # We can inspect the lengths in triggered_rules
        trap_count = 0
        for r in item["triggered_rules"]:
            if r["rule"] == "CADENCE_TRAP_17_23":
                for run_lengths in r["details"]:
                    # Check if max(run) - min(run) <= cadence_tolerance OR len >= 4
                    if len(run_lengths) >= 4 or (max(run_lengths) - min(run_lengths) <= cadence_tolerance):
                        trap_count += 1
        sim_trap_penalty = min(25, trap_count * 12)

        # 3. Burstiness CV penalty: sample-size aware
        sim_cv_penalty = 0
        if total_sents >= min_sentences_for_cv:
            if cv < 0.35:
                # continuous scaling based on deficit
                deficit = 0.35 - cv
                sim_cv_penalty = min(25, int(deficit * 50))
            elif cv < 0.42:
                sim_cv_penalty = 5
            elif cv > 1.15:
                sim_cv_penalty = min(15, int((cv - 1.15) * 20))

        # 4. Lexicon penalty
        lexicon_count = 0
        for r in item["triggered_rules"]:
            if r["rule"] == "LEXICON_TELLS":
                lexicon_count = r["unique_count"]
        sim_lex_penalty = min(30, lexicon_count * 8)

        # 5. Monotony penalty
        monotony_count = 0
        for r in item["triggered_rules"]:
            if r["rule"] == "OPENER_MONOTONY":
                monotony_count = r["count"]
        sim_mon_penalty = min(15, monotony_count * 8)

        sim_score = 100 - (sim_dash_penalty + sim_trap_penalty + sim_cv_penalty + sim_lex_penalty + sim_mon_penalty)
        sim_score = max(0, min(100, sim_score))

        # New decision: is_passed if sim_score >= score_cutoff
        # NO hard binary low_cv gate!
        # NO hard binary zero_dash gate!
        sim_passed = (sim_score >= score_cutoff)
        pred = "HUMAN" if sim_passed else "AI"

        if gt == "AI" and pred == "AI":
            tp += 1
        elif gt == "HUMAN" and pred == "HUMAN":
            tn += 1
        elif gt == "HUMAN" and pred == "AI":
            fp += 1
        elif gt == "AI" and pred == "HUMAN":
            fn += 1

    total = len(data)
    acc = (tp + tn) / total
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0
    rec = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) > 0 else 0
    fpr = fp / (tn + fp)
    fnr = fn / (tp + fn)

    return {
        "acc": acc, "prec": prec, "rec": rec, "f1": f1,
        "fpr": fpr, "fnr": fnr,
        "tp": tp, "tn": tn, "fp": fp, "fn": fn
    }


print(f"{'Cutoff':<8} | {'Tol':<5} | {'Acc':<7} | {'FPR':<7} | {'FNR':<7} | {'Prec':<7} | {'Rec':<7} | {'F1':<7} | {'TP':<3} | {'TN':<3} | {'FP':<3} | {'FN':<3}")
print("-" * 85)
for cutoff in [65, 70, 72, 75, 78]:
    for tol in [1, 2]:
        res = simulate(cadence_tolerance=tol, score_cutoff=cutoff)
        print(f"{cutoff:<8} | {tol:<5} | {res['acc']*100:<6.1f}% | {res['fpr']*100:<6.1f}% | {res['fnr']*100:<6.1f}% | {res['prec']*100:<6.1f}% | {res['rec']*100:<6.1f}% | {res['f1']*100:<6.1f}% | {res['tp']:<3} | {res['tn']:<3} | {res['fp']:<3} | {res['fn']:<3}")
