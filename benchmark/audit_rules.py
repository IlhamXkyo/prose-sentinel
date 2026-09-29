import json
import sys
from pathlib import Path
from collections import defaultdict

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from sentinel.analyzer import analyze_text

def run_rule_audit():
    results_path = Path("benchmark/results/phase6.json")
    with open(results_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    def get_cohort(cid):
        if cid.startswith("h0") or cid.startswith("h10"):
            return "CORE_HUMAN"
        elif cid.startswith("ai0") or cid.startswith("ai10"):
            return "CORE_AI"
        elif cid.startswith("ai_eh") or cid.startswith("he_ai"):
            return "HYBRID"
        elif cid.startswith("style_"):
            return "ADVERSARIAL"
        return "OTHER"

    cohorts = {
        "ALL": data,
        "CORE_HUMAN": [d for d in data if get_cohort(d["id"]) == "CORE_HUMAN"],
        "CORE_AI": [d for d in data if get_cohort(d["id"]) == "CORE_AI"],
        "HYBRID": [d for d in data if get_cohort(d["id"]) == "HYBRID"],
        "ADVERSARIAL": [d for d in data if get_cohort(d["id"]) == "ADVERSARIAL"]
    }

    rule_keys = [
        "CV_LOW",
        "CV_BIMODAL",
        "CADENCE_SYMMETRY",
        "CADENCE_LONG_RUNS",
        "LEXICAL_TELLS",
        "OPENER_MONOTONY",
        "EDITORIAL_DASH",
        "EDITORIAL_DOUBLE_SPACES"
    ]

    stats = {cat: {r: 0 for r in rule_keys} for cat in cohorts}
    counts = {cat: len(cohorts[cat]) for cat in cohorts}

    for item in data:
        cid = item["id"]
        c_name = get_cohort(cid)
        metrics = item.get("metrics", {})
        anomalies = item.get("style_anomalies", [])
        editorial = item.get("editorial_violations", {})

        triggers = {
            "CV_LOW": any("Variasi panjang kalimat rendah" in a for a in anomalies),
            "CV_BIMODAL": any("Fluktuasi ritme bimodal" in a for a in anomalies),
            "CADENCE_SYMMETRY": metrics.get("cadence_symmetry_runs", 0) > 0,
            "CADENCE_LONG_RUNS": metrics.get("cadence_long_runs", 0) > 0,
            "LEXICAL_TELLS": metrics.get("lexical_tell_density_per_500", 0.0) > 0,
            "OPENER_MONOTONY": any("Monotoni pembuka kalimat" in a for a in anomalies),
            "EDITORIAL_DASH": editorial.get("dash_count", 0) > 0,
            "EDITORIAL_DOUBLE_SPACES": editorial.get("double_spaces", 0) > 0
        }

        for r, hit in triggers.items():
            if hit:
                stats["ALL"][r] += 1
                stats[c_name][r] += 1

    print("=== TABEL AUDIT HIT RATE RULE (FASE 7A) ===")
    print(f"{'Rule Name':<25} | {'Total (40)':<12} | {'Human (10)':<10} | {'AI (10)':<10} | {'Hybrid (10)':<10} | {'Adv (10)':<10}")
    print("-" * 88)
    for r in rule_keys:
        t_all = f"{stats['ALL'][r]}/{counts['ALL']} ({stats['ALL'][r]/counts['ALL']*100:.1f}%)"
        t_hum = f"{stats['CORE_HUMAN'][r]}/{counts['CORE_HUMAN']}"
        t_ai = f"{stats['CORE_AI'][r]}/{counts['CORE_AI']}"
        t_hyb = f"{stats['HYBRID'][r]}/{counts['HYBRID']}"
        t_adv = f"{stats['ADVERSARIAL'][r]}/{counts['ADVERSARIAL']}"
        print(f"{r:<25} | {t_all:<12} | {t_hum:<10} | {t_ai:<10} | {t_hyb:<10} | {t_adv:<10}")

    # Inspect lexical tells
    lexicon_breakdown = defaultdict(lambda: {"total": 0, "CORE_HUMAN": 0, "CORE_AI": 0, "HYBRID": 0, "ADVERSARIAL": 0})
    for path in Path("benchmark/samples").glob("*.txt"):
        name = path.stem
        raw = path.read_text(encoding="utf-8")
        res = analyze_text(raw)
        c_name = get_cohort(name)
        for v in res.lexicon_violations:
            word = v.matched_text.lower()
            lexicon_breakdown[word]["total"] += 1
            lexicon_breakdown[word][c_name] += 1

    print("\n=== RINCIAN LEXICAL TELLS HIT ===")
    if not lexicon_breakdown:
        print("Tidak ada lexical tells yang terpicu sama sekali.")
    else:
        for word, hits in sorted(lexicon_breakdown.items(), key=lambda x: x[1]["total"], reverse=True):
            print(f"- '{word}': Total {hits['total']} (Human: {hits['CORE_HUMAN']}, AI: {hits['CORE_AI']}, Hybrid: {hits['HYBRID']}, Adv: {hits['ADVERSARIAL']})")

    # Inspect dash violations breakdown
    dash_breakdown = defaultdict(lambda: {"total": 0, "CORE_HUMAN": 0, "CORE_AI": 0, "HYBRID": 0, "ADVERSARIAL": 0})
    for path in Path("benchmark/samples").glob("*.txt"):
        name = path.stem
        raw = path.read_text(encoding="utf-8")
        res = analyze_text(raw)
        c_name = get_cohort(name)
        for v in res.editorial_dash_violations:
            rule = v.rule_name
            dash_breakdown[rule]["total"] += 1
            dash_breakdown[rule][c_name] += 1

    print("\n=== RINCIAN EDITORIAL DASH VIOLATIONS ===")
    for rule, hits in sorted(dash_breakdown.items(), key=lambda x: x[1]["total"], reverse=True):
        print(f"- {rule}: Total {hits['total']} (Human: {hits['CORE_HUMAN']}, AI: {hits['CORE_AI']}, Hybrid: {hits['HYBRID']}, Adv: {hits['ADVERSARIAL']})")

if __name__ == "__main__":
    run_rule_audit()
