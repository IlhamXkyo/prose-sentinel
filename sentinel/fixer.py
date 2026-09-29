"""Automated text sanitizer and zero-dash repair engine."""

import re
from typing import Tuple, List, Dict


def repair_dashes(text: str) -> Tuple[str, List[Dict[str, str]]]:
    records = []
    
    # 1. Number range en dash: 2020–2025 -> 2020-2025 (standard ASCII hyphen)
    def fix_num_range(m):
        orig = m.group(0)
        rep = f"{m.group(1)}-{m.group(2)}"
        records.append({"type": "number_range_hyphen", "before": orig, "after": rep})
        return rep

    res = re.sub(r"(\d+)\s*[\u2013\u2014]\s*(\d+)", fix_num_range, text)

    # 2. Paired parenthetical dashes: "word — clause — word" -> "word (clause) word"
    def fix_paired_dash(m):
        orig = m.group(0)
        clause = m.group(1).strip()
        rep = f" ({clause}) "
        records.append({"type": "parenthetical_dash", "before": orig, "after": rep})
        return rep

    res = re.sub(r"\s+[\u2014\u2013]\s+([^—–\n]+?)\s+[\u2014\u2013]\s+", fix_paired_dash, res)

    # 3. Trailing dash in truncated speech / dialogue: "tapi—" -> "tapi..."
    def fix_dialogue_cutoff(m):
        orig = m.group(0)
        word = m.group(1)
        tail = m.group(2)
        rep = f"{word}...{tail}"
        records.append({"type": "dialogue_cutoff", "before": orig, "after": rep})
        return rep

    res = re.sub(r"(\w+)[\u2014\u2013]([\"'\u201d\u2019\n])", fix_dialogue_cutoff, res)

    # 4. Spaced dash: "word — word" -> "word, word"
    def fix_spaced_dash(m):
        orig = m.group(0)
        records.append({"type": "clause_dash_to_comma", "before": orig, "after": ", "})
        return ", "

    res = re.sub(r"\s+[\u2014\u2013]\s+", fix_spaced_dash, res)

    # 5. Spaced double hyphen: "word -- word" -> "word, word"
    res = re.sub(r"\s+--\s+", fix_spaced_dash, res)

    # 6. Unspaced dash attached to words: "kata—kata" -> "kata, kata"
    def fix_inline_dash(m):
        orig = m.group(0)
        w1, w2 = m.group(1), m.group(2)
        rep = f"{w1}, {w2}"
        records.append({"type": "inline_dash_to_comma", "before": orig, "after": rep})
        return rep

    res = re.sub(r"(\w+)[\u2014\u2013](\w+)", fix_inline_dash, res)

    # 7. Any remaining solitary dash
    def fix_residual_dash(m):
        orig = m.group(0)
        records.append({"type": "residual_dash", "before": orig, "after": ", "})
        return ", "

    res = re.sub(r"[\u2014\u2013]", fix_residual_dash, res)

    # Normalization of double spaces and space before punctuation
    res = re.sub(r"[ \t]+", " ", res)
    res = re.sub(r"\s+([,.:;?!])", r"\1", res)
    res = re.sub(r"\(\s+", "(", res)
    res = re.sub(r"\s+\)", ")", res)
    res = re.sub(r",\s*,+", ",", res)

    return res, records
