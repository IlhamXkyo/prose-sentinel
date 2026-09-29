"""Terminal presentation, ANSI color formatting, and JSON serialization.

Formats reports objectively as stylistic and editorial analysis,
without claiming to determine human or AI authorship.
"""

import json
import sys
from typing import Dict, Any
from sentinel.analyzer import AnalysisResult


class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"


def supports_color() -> bool:
    if not hasattr(sys.stdout, "isatty"):
        return False
    return sys.stdout.isatty()


def describe_cv(cv: float) -> str:
    """Categorizes sentence length burstiness coefficient of variation."""
    if cv < 0.30:
        return "very uniform"
    if cv <= 0.45:
        return "uniform"
    if cv <= 0.85:
        return "varied"
    return "highly varied"


def render_terminal_report(result: AnalysisResult, filename: str = "<input>", use_color: bool = True) -> str:
    c = Colors if use_color else None

    def col(text: str, color_code: str) -> str:
        return f"{color_code}{text}{Colors.RESET}" if c else text

    lines = []
    lines.append(f"{col('File:', Colors.BOLD)} {filename}")

    conf_col = Colors.GREEN if result.confidence == "HIGH" else (
        Colors.YELLOW if result.confidence == "MEDIUM" else Colors.RED
    )
    conf_str = col(result.confidence, conf_col + Colors.BOLD)
    lines.append(f"{col('Confidence:', Colors.BOLD)} {conf_str} ({result.total_words} words, {result.total_sentences} sentences)")
    lines.append("")

    # Metrics
    cv_desc = describe_cv(result.burstiness_cv)
    lines.append(col("Metrics:", Colors.BOLD))
    lines.append(f"- Words: {result.total_words}")
    lines.append(f"- Sentences: {result.total_sentences}")
    lines.append(f"- CV: {result.burstiness_cv:.2f} ({cv_desc})")
    lines.append("")

    # Anomalies
    lines.append(col("Anomalies:", Colors.BOLD))
    if result.style_anomalies:
        for a in result.style_anomalies:
            lines.append(f"- {col(a, Colors.YELLOW)}")
    else:
        lines.append("- None")
    lines.append("")

    # Editorial
    lines.append(col("Editorial:", Colors.BOLD))
    editorial_items = []
    dash_count = len(result.editorial_dash_violations)
    if dash_count > 0:
        editorial_items.append(f"Em dash / En dash: {col(str(dash_count), Colors.YELLOW)} found")
    if result.editorial_double_spaces > 0:
        editorial_items.append(f"Double spaces: {col(str(result.editorial_double_spaces), Colors.YELLOW)} found")

    if editorial_items:
        for item in editorial_items:
            lines.append(f"- {item}")
    else:
        lines.append("- None")

    # Note (only if confidence is LOW)
    if result.confidence == "LOW":
        lines.append("")
        lines.append(f"{col('Note:', Colors.DIM + Colors.BOLD)} {col(result.confidence_reason, Colors.DIM)}")

    return "\n".join(lines)


def render_json_report(result: AnalysisResult, filename: str = "<input>") -> str:
    data = {
        "file": filename,
        "confidence": result.confidence,
        "confidence_reason": result.confidence_reason,
        "summary_verdict": result.summary_verdict,
        "metrics": {
            "word_count": result.total_words,
            "sentence_count": result.total_sentences,
            "paragraph_count": result.total_paragraphs,
            "mean_sentence_length": result.mean_sentence_length,
            "stdev_sentence_length": result.stdev_sentence_length,
            "burstiness_cv": result.burstiness_cv,
            "cv_description": describe_cv(result.burstiness_cv),
            "cadence_symmetry_runs": len(result.cadence_symmetry_runs),
            "cadence_long_runs": len(result.cadence_long_runs),
            "lexical_tell_density_per_500": result.lexical_tell_density_per_500,
            "opener_repetition_ratio": result.opener_repetition_ratio,
            "dialogue_density_percent": result.dialogue_ratio,
            "distribution": result.distribution
        },
        "style_anomalies": result.style_anomalies,
        "editorial_violations": {
            "dash_count": len(result.editorial_dash_violations),
            "double_spaces_count": result.editorial_double_spaces,
            "is_zero_dash_compliant": result.is_zero_dash_compliant,
            "dashes": [
                {"line": v.line_number, "rule": v.rule_name, "matched": v.matched_text, "snippet": v.snippet}
                for v in result.editorial_dash_violations
            ]
        },
        "violations": {
            "dash_count": len(result.editorial_dash_violations),
            "dashes": [
                {"line": v.line_number, "rule": v.rule_name, "matched": v.matched_text, "snippet": v.snippet}
                for v in result.editorial_dash_violations
            ],
            "cadence_traps": result.cadence_symmetry_runs,
            "ai_tells_count": len(result.lexicon_violations),
            "ai_tells": [
                {"line": v.line_number, "rule": v.rule_name, "matched": v.matched_text, "suggestion": v.suggestion}
                for v in result.lexicon_violations
            ],
            "opener_monotony": result.monotony_violations,
            "overused_speech_tags": result.overused_tags
        }
    }
    return json.dumps(data, indent=2, ensure_ascii=False)
