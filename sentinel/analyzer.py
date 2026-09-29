"""Text segmentation, stylometrics, and diagnostic analysis.

Analyzes sentence-length variation, cadence symmetry, lexical tell density,
and opener repetition. Separates editorial linting from anomaly scoring.
"""

import math
import re
from dataclasses import dataclass, field
from typing import List, Dict, Any, Tuple

from sentinel.rules import (
    CADENCE_ZONE_MIN,
    CADENCE_ZONE_MAX,
    CADENCE_SYMMETRY_DIFF,
    CADENCE_SYMMETRY_MIN_RUN,
    CADENCE_LONG_UNIFORM_RUN,
    EXP_CV_BENCHMARK,
    EXP_CV_SLOPE,
    EXP_CV_MIN_SENTENCES,
    MIN_PARAGRAPH_SENTS_FOR_MONOTONY,
    OPENER_MONOTONY_THRESHOLD,
    CONFIDENCE_MIN_WORDS_HIGH,
    CONFIDENCE_MIN_SENTS_HIGH,
    CONFIDENCE_MIN_WORDS_MED,
    CONFIDENCE_MIN_SENTS_MED,
    DASH_PATTERNS,
    LEXICON_ID,
    LEXICON_EN,
    OPENERS_ID,
    OPENERS_EN,
    COMMON_SPEECH_VERBS_ID,
    ABBREVIATIONS,
)


@dataclass
class SentenceInfo:
    text: str
    word_count: int
    paragraph_index: int
    sentence_index: int


@dataclass
class Violation:
    line_number: int
    rule_name: str
    matched_text: str
    suggestion: str
    snippet: str


@dataclass
class AnalysisResult:
    # Basic counts
    total_words: int = 0
    total_sentences: int = 0
    total_paragraphs: int = 0
    mean_sentence_length: float = 0.0
    stdev_sentence_length: float = 0.0
    burstiness_cv: float = 0.0

    # Cadence and Symmetry Telemetry
    distribution: Dict[str, int] = field(default_factory=dict)
    cadence_symmetry_runs: List[Dict[str, Any]] = field(default_factory=list)
    cadence_long_runs: List[Dict[str, Any]] = field(default_factory=list)

    # Lexical and Syntactic Patterns
    lexicon_violations: List[Violation] = field(default_factory=list)
    lexical_tell_density_per_500: float = 0.0
    monotony_violations: List[Dict[str, Any]] = field(default_factory=list)
    opener_repetition_ratio: float = 0.0

    # Fiction / Dialogue
    dialogue_words: int = 0
    dialogue_ratio: float = 0.0
    dialogue_tags: Dict[str, int] = field(default_factory=dict)
    overused_tags: List[Tuple[str, int]] = field(default_factory=list)

    # Editorial Linting (Independent of Naturalness Score)
    editorial_dash_violations: List[Violation] = field(default_factory=list)
    editorial_double_spaces: int = 0
    is_zero_dash_compliant: bool = True

    # Style Naturalness Scoring (Describes style patterns; not human authorship proof)
    style_naturalness_score: int = 100
    confidence: str = "LOW"  # LOW, MEDIUM, HIGH
    confidence_reason: str = ""
    style_anomalies: List[str] = field(default_factory=list)

    # Aliases for backward compatibility
    authenticity_score: int = 100
    dash_violations: List[Violation] = field(default_factory=list)
    cadence_traps: List[Dict[str, Any]] = field(default_factory=list)
    is_passed: bool = True
    summary_verdict: str = "INSUFFICIENT_DATA"


def split_into_paragraphs(raw_text: str) -> List[str]:
    chunks = re.split(r"\n\s*\n", raw_text.strip())
    return [c.strip() for c in chunks if c.strip()]


def split_paragraph_into_sentences(paragraph: str) -> List[str]:
    protected = paragraph
    token_map = {}

    def replace_abbr(m):
        tok = f"__ABBR_{len(token_map)}__"
        token_map[tok] = m.group(0)
        return tok

    abbr_regex = re.compile(
        r"\b(?:" + "|".join(re.escape(a) for a in ABBREVIATIONS) + r")",
        re.IGNORECASE
    )
    protected = abbr_regex.sub(replace_abbr, protected)

    def replace_dec(m):
        tok = f"__DEC_{len(token_map)}__"
        token_map[tok] = m.group(0)
        return tok

    protected = re.sub(r"\b\d+\.\d+\b", replace_dec, protected)

    pattern = re.compile(r"([.!?]+[\"'\u201d\u2019]?)(?:\s+|\Z)")
    parts = pattern.split(protected)

    sentences = []
    current = ""
    for part in parts:
        if not part:
            continue
        current += part
        if re.search(r"[.!?]+[\"'\u201d\u2019]?$", part):
            restored = current.strip()
            for tok, orig in token_map.items():
                restored = restored.replace(tok, orig)
            if restored:
                sentences.append(restored)
            current = ""

    if current.strip():
        restored = current.strip()
        for tok, orig in token_map.items():
            restored = restored.replace(tok, orig)
        if restored:
            sentences.append(restored)

    return sentences


def count_words(text: str) -> int:
    cleaned = re.sub(r"[^\w\s\-]", "", text)
    words = [w for w in cleaned.split() if w]
    return len(words)


def extract_dialogue(text: str) -> Tuple[int, List[str], str]:
    quote_pattern = re.compile(r'["\u201c](.*?)["\u201d]', re.DOTALL)
    spoken_chunks = quote_pattern.findall(text)
    dialogue_word_count = sum(count_words(chunk) for chunk in spoken_chunks)
    narrative_only = quote_pattern.sub(" ", text)
    return dialogue_word_count, spoken_chunks, narrative_only


def analyze_cadence_patterns(sentences: List[SentenceInfo]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Detects strict symmetry runs and long uniform runs in sentence lengths."""
    symmetry_runs = []
    long_runs = []
    n = len(sentences)

    # 1. Strict Symmetry Runs: sequences of sentences where max - min <= 2
    # Checks both standard cadence zone (14-24 words, min run 3) and staccato zone (<= 7 words, min run 4)
    i = 0
    while i < n:
        is_standard_zone = CADENCE_ZONE_MIN <= sentences[i].word_count <= CADENCE_ZONE_MAX
        is_staccato_zone = sentences[i].word_count <= 7

        if is_standard_zone or is_staccato_zone:
            run = [sentences[i]]
            j = i + 1
            while j < n:
                curr_len = sentences[j].word_count
                matches_zone = (CADENCE_ZONE_MIN <= curr_len <= CADENCE_ZONE_MAX) if is_standard_zone else (curr_len <= 7)
                if matches_zone:
                    test_lengths = [s.word_count for s in run] + [curr_len]
                    if max(test_lengths) - min(test_lengths) <= CADENCE_SYMMETRY_DIFF:
                        run.append(sentences[j])
                        j += 1
                        continue
                break

            min_run = CADENCE_SYMMETRY_MIN_RUN if is_standard_zone else 4
            if len(run) >= min_run:
                lengths = [s.word_count for s in run]
                symmetry_runs.append({
                    "start_index": i + 1,
                    "count": len(run),
                    "lengths": lengths,
                    "preview": [s.text[:60] + "..." if len(s.text) > 60 else s.text for s in run]
                })
                i = j
                continue
        i += 1

    # 2. Long Uniform Runs: sequences of >= 4 sentences in middle zone
    current_long = []
    start_long = 0
    for idx, s in enumerate(sentences):
        if 15 <= s.word_count <= 23:
            if not current_long:
                start_long = idx + 1
            current_long.append(s)
        else:
            if len(current_long) >= CADENCE_LONG_UNIFORM_RUN:
                long_runs.append({
                    "start_index": start_long,
                    "count": len(current_long),
                    "lengths": [item.word_count for item in current_long],
                    "preview": [item.text[:60] + "..." if len(item.text) > 60 else item.text for item in current_long]
                })
            current_long = []
    if len(current_long) >= CADENCE_LONG_UNIFORM_RUN:
        long_runs.append({
            "start_index": start_long,
            "count": len(current_long),
            "lengths": [item.word_count for item in current_long],
            "preview": [item.text[:60] + "..." if len(item.text) > 60 else item.text for item in current_long]
        })

    return symmetry_runs, long_runs


def find_editorial_dash_violations(raw_text: str) -> List[Violation]:
    violations = []
    lines = raw_text.splitlines()
    for line_idx, line in enumerate(lines, start=1):
        for pattern_str, label in DASH_PATTERNS:
            for match in re.finditer(pattern_str, line):
                start_c = max(0, match.start() - 20)
                end_c = min(len(line), match.end() + 20)
                snippet = line[start_c:end_c].strip()
                violations.append(Violation(
                    line_number=line_idx,
                    rule_name=label,
                    matched_text=match.group(0),
                    suggestion="Ganti dengan titik, koma, titik dua, atau kurung jika menghendaki gaya tanpa tanda pisah.",
                    snippet=snippet
                ))
    return violations


def count_double_spaces(raw_text: str) -> int:
    return len(re.findall(r"[^\n ][ ]{2,}[^\n ]", raw_text))


def find_lexicon_violations(raw_text: str) -> List[Violation]:
    violations = []
    lines = raw_text.splitlines()
    all_lexicons = LEXICON_ID + LEXICON_EN

    for line_idx, line in enumerate(lines, start=1):
        for pattern_str, category, suggestion in all_lexicons:
            for match in re.finditer(pattern_str, line, re.IGNORECASE):
                start_c = max(0, match.start() - 20)
                end_c = min(len(line), match.end() + 20)
                snippet = line[start_c:end_c].strip()
                violations.append(Violation(
                    line_number=line_idx,
                    rule_name=category,
                    matched_text=match.group(0),
                    suggestion=suggestion,
                    snippet=snippet
                ))
    return violations


def analyze_monotony(paragraphs: List[str]) -> Tuple[List[Dict[str, Any]], float]:
    from collections import Counter
    monotony = []
    target_openers = set(OPENERS_ID + OPENERS_EN)
    total_flagged_across_doc = 0
    total_eligible_sentences = 0
    strip_chars = '.,!?:;"\'()[]{}'

    for p_idx, p in enumerate(paragraphs, start=1):
        sents = split_paragraph_into_sentences(p)
        if len(sents) < MIN_PARAGRAPH_SENTS_FOR_MONOTONY:
            continue

        total_eligible_sentences += len(sents)
        opener_matches = []
        first_words = []
        for s in sents:
            words = s.lower().strip().split()
            if not words:
                continue
            first_word = words[0].strip(strip_chars)
            second_word = words[1].strip(strip_chars) if len(words) > 1 else ""
            two_words = f"{first_word} {second_word}".strip()

            first_words.append(first_word)

            matched = None
            if two_words in target_openers:
                matched = two_words
            elif first_word in target_openers:
                matched = first_word

            if matched:
                opener_matches.append(matched)

        # 1. Check static connector openers
        ratio = len(opener_matches) / len(sents)
        flagged = False

        if ratio >= OPENER_MONOTONY_THRESHOLD:
            total_flagged_across_doc += len(opener_matches)
            monotony.append({
                "paragraph_number": p_idx,
                "sentence_count": len(sents),
                "flagged_openers": opener_matches,
                "ratio": round(ratio, 2)
            })
            flagged = True

        # 2. Check dynamic identical first word repetition (e.g. repetitive pronouns or words)
        if not flagged and first_words:
            word_counts = Counter(first_words)
            max_word, max_cnt = word_counts.most_common(1)[0]
            dyn_ratio = max_cnt / len(sents)
            if dyn_ratio >= OPENER_MONOTONY_THRESHOLD and max_cnt >= 3:
                total_flagged_across_doc += max_cnt
                monotony.append({
                    "paragraph_number": p_idx,
                    "sentence_count": len(sents),
                    "flagged_openers": [f"{max_word} ({max_cnt}/{len(sents)})"],
                    "ratio": round(dyn_ratio, 2)
                })

    overall_ratio = round(total_flagged_across_doc / total_eligible_sentences, 3) if total_eligible_sentences > 0 else 0.0
    return monotony, overall_ratio


def analyze_dialogue_tags(narrative_text: str) -> Tuple[Dict[str, int], List[Tuple[str, int]]]:
    words = re.findall(r"\b\w+\b", narrative_text.lower())
    tag_counts = {}
    for w in words:
        for verb in COMMON_SPEECH_VERBS_ID:
            if w == verb or w.startswith(verb) or w.endswith(verb):
                tag_counts[verb] = tag_counts.get(verb, 0) + 1
                break

    overused = []
    total_tags = sum(tag_counts.values())
    for tag, cnt in tag_counts.items():
        if cnt >= 4 and (total_tags > 0 and (cnt / total_tags) >= 0.28):
            overused.append((tag, cnt))

    return tag_counts, overused


def evaluate_confidence(word_count: int, sentence_count: int) -> Tuple[str, str]:
    if sentence_count < CONFIDENCE_MIN_SENTS_MED or word_count < CONFIDENCE_MIN_WORDS_MED:
        return "LOW", f"Ukuran sampel kecil ({word_count} kata, {sentence_count} kalimat). Estimasi varians tidak stabil; inferensi stilometri lemah."
    if sentence_count >= CONFIDENCE_MIN_SENTS_HIGH and word_count >= CONFIDENCE_MIN_WORDS_HIGH:
        return "HIGH", f"Ukuran sampel memadai ({word_count} kata, {sentence_count} kalimat) untuk estimasi variasi kalimat yang stabil."
    return "MEDIUM", f"Ukuran sampel moderat ({word_count} kata, {sentence_count} kalimat)."


def calculate_style_naturalness_score(
    burstiness_cv: float,
    sentence_count: int,
    total_words: int,
    symmetry_runs_count: int,
    long_runs_count: int,
    lexicon_count: int,
    tell_density_per_500: float,
    monotony_count: int
) -> Tuple[int, List[str]]:
    score = 100
    anomalies = []

    # 1. Burstiness / Sentence length variation (Continuous, sample-size aware)
    if sentence_count >= EXP_CV_MIN_SENTENCES:
        if burstiness_cv < EXP_CV_BENCHMARK:
            deficit = EXP_CV_BENCHMARK - burstiness_cv
            cv_penalty = min(20, max(0, int(deficit * EXP_CV_SLOPE)))
            if cv_penalty > 0:
                score -= cv_penalty
                anomalies.append(f"Variasi panjang kalimat rendah (CV: {burstiness_cv:.2f} < {EXP_CV_BENCHMARK:.2f})")
        elif burstiness_cv > 1.15:
            # Extreme bimodal fluctuation penalty
            excess = burstiness_cv - 1.15
            bimodal_penalty = min(15, int(excess * 20))
            if bimodal_penalty > 0:
                score -= bimodal_penalty
                anomalies.append(f"Fluktuasi ritme bimodal ekstrem (CV: {burstiness_cv:.2f} > 1.15)")

    # 2. Cadence Symmetry Anomalies
    if symmetry_runs_count > 0:
        sym_penalty = min(20, symmetry_runs_count * 10)
        score -= sym_penalty
        anomalies.append(f"Simetri ritme kaku: {symmetry_runs_count} runtutan kalimat dengan selisih panjang <= {CADENCE_SYMMETRY_DIFF} kata")

    if long_runs_count > 0:
        long_penalty = min(15, long_runs_count * 5)
        score -= long_penalty
        anomalies.append(f"Keseragaman kalimat panjang: {long_runs_count} runtutan kalimat berpanjang seragam (>= {CADENCE_LONG_UNIFORM_RUN} kalimat)")

    # 3. Lexical Tell Density (Per 500 words, capped)
    if lexicon_count > 0:
        lex_penalty = min(25, int(tell_density_per_500 * 4))
        score -= lex_penalty
        anomalies.append(f"Kepadatan leksikon formulaik: {lexicon_count} temuan ({tell_density_per_500:.1f} per 500 kata)")

    # 4. Opener Monotony (Only evaluated if paragraph has >= 4 sentences)
    if monotony_count > 0:
        mon_penalty = min(25, monotony_count * 15)
        score -= mon_penalty
        anomalies.append(f"Monotoni pembuka kalimat: {monotony_count} paragraf dengan >= {int(OPENER_MONOTONY_THRESHOLD*100)}% kata awal seragam")

    return max(0, min(100, score)), anomalies


def analyze_text(raw_text: str) -> AnalysisResult:
    result = AnalysisResult()
    if not raw_text.strip():
        result.summary_verdict = "EMPTY"
        result.is_passed = False
        return result

    paragraphs = split_into_paragraphs(raw_text)
    result.total_paragraphs = len(paragraphs)

    sentences_info: List[SentenceInfo] = []
    sent_idx = 1
    for p_idx, p in enumerate(paragraphs, start=1):
        sents = split_paragraph_into_sentences(p)
        for s in sents:
            wc = count_words(s)
            if wc > 0:
                sentences_info.append(SentenceInfo(
                    text=s,
                    word_count=wc,
                    paragraph_index=p_idx,
                    sentence_index=sent_idx
                ))
                sent_idx += 1

    result.total_sentences = len(sentences_info)
    lengths = [s.word_count for s in sentences_info]
    result.total_words = sum(lengths)

    if lengths:
        mean_len = sum(lengths) / len(lengths)
        result.mean_sentence_length = round(mean_len, 2)
        if len(lengths) > 1:
            variance = sum((x - mean_len) ** 2 for x in lengths) / (len(lengths) - 1)
            stdev = math.sqrt(variance)
            result.stdev_sentence_length = round(stdev, 2)
            result.burstiness_cv = round(stdev / mean_len, 3) if mean_len > 0 else 0.0
        else:
            result.stdev_sentence_length = 0.0
            result.burstiness_cv = 0.0

    # Distribution bands
    result.distribution = {
        "short_under_10": sum(1 for x in lengths if x < 10),
        "balanced_10_16": sum(1 for x in lengths if 10 <= x <= 16),
        "trap_zone_17_23": sum(1 for x in lengths if 17 <= x <= 23),
        "flowing_24_27": sum(1 for x in lengths if 24 <= x <= 27),
        "long_28_plus": sum(1 for x in lengths if x >= 28),
    }

    # Cadence symmetry and long uniform runs
    symmetry_runs, long_runs = analyze_cadence_patterns(sentences_info)
    result.cadence_symmetry_runs = symmetry_runs
    result.cadence_long_runs = long_runs
    result.cadence_traps = symmetry_runs  # Alias for backward compatibility

    # Editorial Linting (Independent of Naturalness score)
    result.editorial_dash_violations = find_editorial_dash_violations(raw_text)
    result.dash_violations = result.editorial_dash_violations  # Alias for backward compatibility
    result.editorial_double_spaces = count_double_spaces(raw_text)
    result.is_zero_dash_compliant = len(result.editorial_dash_violations) == 0

    # Lexical tells and density
    result.lexicon_violations = find_lexicon_violations(raw_text)
    unique_tells_count = len({v.matched_text.lower() for v in result.lexicon_violations})
    result.lexical_tell_density_per_500 = round(
        (unique_tells_count / result.total_words) * 500, 2
    ) if result.total_words > 0 else 0.0

    # Opener monotony
    result.monotony_violations, result.opener_repetition_ratio = analyze_monotony(paragraphs)

    # Dialogue telemetry
    dialogue_words, _, narrative_text = extract_dialogue(raw_text)
    result.dialogue_words = dialogue_words
    result.dialogue_ratio = round((dialogue_words / result.total_words) * 100, 1) if result.total_words > 0 else 0.0
    result.dialogue_tags, result.overused_tags = analyze_dialogue_tags(narrative_text)

    # Confidence evaluation
    result.confidence, result.confidence_reason = evaluate_confidence(result.total_words, result.total_sentences)

    # Style Naturalness Scoring (ZERO_DASH does NOT affect this score)
    nat_score, anomalies = calculate_style_naturalness_score(
        burstiness_cv=result.burstiness_cv,
        sentence_count=result.total_sentences,
        total_words=result.total_words,
        symmetry_runs_count=len(result.cadence_symmetry_runs),
        long_runs_count=len(result.cadence_long_runs),
        lexicon_count=unique_tells_count,
        tell_density_per_500=result.lexical_tell_density_per_500,
        monotony_count=len(result.monotony_violations)
    )
    result.style_naturalness_score = nat_score
    result.authenticity_score = nat_score  # Alias for backward compatibility
    result.style_anomalies = anomalies

    # Final verdict
    if result.confidence == "LOW":
        result.summary_verdict = "INSUFFICIENT_DATA (Confidence LOW: Sample size small)"
    else:
        result.summary_verdict = "STYLE_ANALYZED" if not result.style_anomalies else "STYLE_ANOMALOUS"

    return result
