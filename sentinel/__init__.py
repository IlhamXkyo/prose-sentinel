"""ProseSentinel: CLI Prose Style Anomaly Analysis & Editorial Linting.

Public API:
    analyze(text: str) -> dict
    fix(text: str) -> str
    report(data: dict) -> str
"""

import json
from typing import Dict, Any
from sentinel.analyzer import analyze_text, AnalysisResult
from sentinel.fixer import repair_dashes
from sentinel.reporter import render_terminal_report, render_json_report

__version__ = "0.7.0"


def analyze(text: str) -> Dict[str, Any]:
    """Analyzes prose text and returns a stylometric metrics dictionary."""
    result = analyze_text(text)
    return json.loads(render_json_report(result, filename="<string>"))


def fix(text: str) -> str:
    """Repairs dashes and typographical spacing violations in text."""
    repaired, _ = repair_dashes(text)
    return repaired


def report(data: Dict[str, Any], color: bool = False) -> str:
    """Formats an analysis dictionary into a terminal report string."""
    res = AnalysisResult()
    res.total_words = data.get("word_count", 0) or data.get("metrics", {}).get("word_count", 0)
    res.total_sentences = data.get("sentence_count", 0) or data.get("metrics", {}).get("sentence_count", 0)
    res.total_paragraphs = data.get("paragraph_count", 0) or data.get("metrics", {}).get("paragraph_count", 0)
    res.mean_sentence_length = data.get("mean_sentence_length", 0.0) or data.get("metrics", {}).get("mean_sentence_length", 0.0)
    res.stdev_sentence_length = data.get("stdev_sentence_length", 0.0) or data.get("metrics", {}).get("stdev_sentence_length", 0.0)
    res.burstiness_cv = data.get("burstiness_cv", 0.0) or data.get("metrics", {}).get("burstiness_cv", 0.0)
    res.style_naturalness_score = data.get("style_naturalness_score", 100)
    res.confidence = data.get("confidence", "LOW")
    res.confidence_reason = data.get("confidence_reason", "")
    res.summary_verdict = data.get("summary_verdict", "INSUFFICIENT_DATA")
    res.style_anomalies = data.get("style_anomalies", [])
    res.editorial_dash_violations = []
    res.editorial_double_spaces = data.get("editorial_violations", {}).get("double_spaces_count", 0)
    res.is_zero_dash_compliant = data.get("editorial_violations", {}).get("is_zero_dash_compliant", True)
    res.distribution = data.get("metrics", {}).get("distribution", {})
    return render_terminal_report(res, filename="<api>", use_color=color)


__all__ = ["__version__", "analyze", "fix", "report", "analyze_text", "repair_dashes"]
