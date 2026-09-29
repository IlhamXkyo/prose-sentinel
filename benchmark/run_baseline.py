"""Executes baseline benchmark run across all 40 samples using unchanged ProseSentinel."""

import json
import sys
from pathlib import Path
from typing import Dict, Any, List

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from sentinel.analyzer import analyze_text

SAMPLES_DIR = ROOT_DIR / "benchmark" / "samples"
RESULTS_DIR = ROOT_DIR / "benchmark" / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def run_baseline():
    meta_files = sorted(list(SAMPLES_DIR.glob("*.meta.json")))
    if not meta_files:
        print("No metadata files found in benchmark/samples!")
        return

    all_results: List[Dict[str, Any]] = []

    for mf in meta_files:
        meta = json.loads(mf.read_text(encoding="utf-8"))
        sid = meta["id"]
        txt_path = SAMPLES_DIR / f"{sid}.txt"
        text = txt_path.read_text(encoding="utf-8")

        res = analyze_text(text)

        # Catalog triggered vs untriggered rules
        triggered = []
        untriggered = []

        # 1. Zero-Dash Rule
        if res.dash_violations:
            triggered.append({
                "rule": "ZERO_DASH",
                "count": len(res.dash_violations),
                "details": [v.rule_name for v in res.dash_violations]
            })
        else:
            untriggered.append("ZERO_DASH")

        # 2. Cadence Trap Rule (17-23 words run >= 3)
        if res.cadence_traps:
            triggered.append({
                "rule": "CADENCE_TRAP_17_23",
                "count": len(res.cadence_traps),
                "details": [t["lengths"] for t in res.cadence_traps]
            })
        else:
            untriggered.append("CADENCE_TRAP_17_23")

        # 3. Burstiness CV Penalties & Gate
        cv_triggers = []
        if res.burstiness_cv < 0.35:
            cv_triggers.append("CV_BELOW_0.35_PENALTY_25")
        elif res.burstiness_cv < 0.45:
            cv_triggers.append("CV_BELOW_0.45_PENALTY_12")
        elif res.burstiness_cv > 1.05:
            cv_triggers.append("CV_ABOVE_1.05_PENALTY_5")

        if res.burstiness_cv < 0.38 and res.total_sentences >= 5:
            cv_triggers.append("HARD_GATE_LOW_CV_REJECTION")

        if cv_triggers:
            triggered.append({
                "rule": "BURSTINESS_CV",
                "cv": res.burstiness_cv,
                "details": cv_triggers
            })
        else:
            untriggered.append("BURSTINESS_CV")

        # 4. Lexicon Tells
        if res.lexicon_violations:
            unique_tells = list(set(v.matched_text.lower() for v in res.lexicon_violations))
            triggered.append({
                "rule": "LEXICON_TELLS",
                "count": len(res.lexicon_violations),
                "unique_count": len(unique_tells),
                "details": unique_tells
            })
        else:
            untriggered.append("LEXICON_TELLS")

        # 5. Opener Monotony
        if res.monotony_violations:
            triggered.append({
                "rule": "OPENER_MONOTONY",
                "count": len(res.monotony_violations),
                "details": [m["flagged_openers"] for m in res.monotony_violations]
            })
        else:
            untriggered.append("OPENER_MONOTONY")

        # 6. Low Score Hard Gate
        if res.authenticity_score < 75:
            triggered.append({
                "rule": "HARD_GATE_LOW_SCORE_REJECTION",
                "score": res.authenticity_score
            })
        else:
            untriggered.append("HARD_GATE_LOW_SCORE_REJECTION")

        sample_record = {
            "id": sid,
            "label": meta["label"],
            "genre": meta["genre"],
            "word_count": res.total_words,
            "sentence_count": res.total_sentences,
            "provenance": meta["provenance"],
            "notes": meta["notes"],
            "metrics": {
                "score": res.authenticity_score,
                "is_passed": res.is_passed,
                "verdict": res.summary_verdict,
                "mean_sentence_length": res.mean_sentence_length,
                "stdev_sentence_length": res.stdev_sentence_length,
                "burstiness_cv": res.burstiness_cv,
                "dialogue_ratio": res.dialogue_ratio,
                "distribution": res.distribution
            },
            "triggered_rules": triggered,
            "untriggered_rules": untriggered
        }
        all_results.append(sample_record)

    out_file = RESULTS_DIR / "baseline.json"
    out_file.write_text(json.dumps(all_results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Baseline benchmark completed on {len(all_results)} samples.")
    print(f"Raw results written to: {out_file}")


if __name__ == "__main__":
    run_baseline()
