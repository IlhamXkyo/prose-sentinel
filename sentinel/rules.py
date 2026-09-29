"""Rules, lexicons, and metric thresholds for prose style and anomaly analysis.

NOTE: All thresholds in this file are baseline engineering parameters.
They are documented as experimental and subject to revision as larger
multi-genre corpora become available.
"""

from sentinel.config import settings

# Cadence Symmetry Parameters (Configurable)
CADENCE_ZONE_MIN = settings.cadence_zone_min
CADENCE_ZONE_MAX = settings.cadence_zone_max
CADENCE_SYMMETRY_DIFF = settings.cadence_symmetry_diff
CADENCE_SYMMETRY_MIN_RUN = settings.cadence_symmetry_min_run
CADENCE_LONG_UNIFORM_RUN = settings.cadence_long_uniform_run

# Burstiness / CV Parameters (Configurable)
EXP_CV_BENCHMARK = settings.exp_cv_benchmark
EXP_CV_SLOPE = settings.exp_cv_slope
EXP_CV_MIN_SENTENCES = settings.exp_cv_min_sentences
CV_BIMODAL_THRESHOLD = settings.cv_bimodal_threshold

# Opener Monotony Parameters (Configurable)
MIN_PARAGRAPH_SENTS_FOR_MONOTONY = settings.min_paragraph_sents_for_monotony
OPENER_MONOTONY_THRESHOLD = settings.opener_monotony_threshold

# Sample Size Confidence Thresholds (Configurable)
CONFIDENCE_MIN_WORDS_HIGH = settings.confidence_min_words_high
CONFIDENCE_MIN_SENTS_HIGH = settings.confidence_min_sents_high
CONFIDENCE_MIN_WORDS_MED = settings.confidence_min_words_med
CONFIDENCE_MIN_SENTS_MED = settings.confidence_min_sents_med

# Editorial Linting Patterns (Separated from anomaly scoring)
DASH_PATTERNS = [
    (r"\u2014", "Em Dash (\u2014)"),
    (r"\u2013", "En Dash (\u2013)"),
    (r"\s--\s", "Spaced Double Dash ( -- )"),
]

# Lexical tells for editorial inspection and density measurement
LEXICON_ID = [
    (r"\bmenyelami\b", "AI Tell (Delve clone)", "pakai 'mempelajari', 'membahas', atau 'melihat'"),
    (r"\bmenelisik\b", "AI Tell (Overused audit)", "pakai 'memeriksa', 'mengamati', atau 'mengecek'"),
    (r"\blanskap\b", "AI Tell (Poetic abstraction)", "pakai 'bidang', 'pasar', atau 'lingkungan'"),
    (r"\bpermadani\b", "AI Tell (Tapestry clone)", "sebutkan langsung konteks riilnya"),
    (r"\bfondasi krusial\b", "AI Puffer phrase", "jelaskan fungsinya secara konkret"),
    (r"\bmerupakan bukti nyata\b", "AI Puffer phrase", "pakai 'membuktikan' atau sebutkan faktanya"),
    (r"\bberperan penting dalam\b", "AI Puffer phrase", "tulis tindakan aktif subjek secara langsung"),
    (r"\bmemainkan peran\b", "AI Puffer phrase", "tulis langsung kontribusi riilnya"),
    (r"\bdi tengah pesatnya\b", "AI Formulaic transition", "mulai langsung dari fakta atau peristiwa"),
    (r"\bdi era (?:modern|digital)\b", "AI Formulaic transition", "hapus pembuka klise ini"),
    (r"\btak kalah penting\b", "AI Transition tell", "nyatakan poin berikutnya langsung"),
    (r"\blebih lanjut lagi\b", "AI Transition tell", "pakai 'selain itu' atau langsung ke topik"),
    (r"\bsangat (?:krusial|penting|signifikan)\b", "AI Significance puffer", "tunjukkan dampak spesifik"),
    (r"\bmenggarisbawahi\b", "AI Analytical verb", "pakai 'menegaskan' atau 'menekankan'"),
    (r"\bmemfasilitasi\b", "AI Corporate verb", "pakai 'membantu' atau 'memudahkan'"),
    (r"\bmengoptimalkan\b", "AI Corporate verb", "pakai 'memperbaiki' atau 'meningkatkan'"),
    (r"\bkomprehensif\b", "AI Fluff adjective", "pakai 'lengkap' atau 'menyeluruh'"),
    (r"\bholistik\b", "AI Fluff adjective", "sebutkan cakupannya secara nyata"),
    (r"\btransformasi yang mendalam\b", "AI Puffer phrase", "jelaskan perubahannya secara konkret"),
]

LEXICON_EN = [
    (r"\bdelve\b", "AI Tell", "use 'examine', 'explore', or 'look into'"),
    (r"\btapestry\b", "AI Tell", "name the specific structure or context"),
    (r"\bpivotal\b", "AI Significance puffer", "state the concrete outcome"),
    (r"\bcrucial role\b", "AI Tell phrase", "state what the subject actually did"),
    (r"\btestament to\b", "AI Formulaic praise", "show the tangible evidence"),
    (r"\bfoster\b", "AI Corporate verb", "use 'build', 'encourage', or 'grow'"),
    (r"\bparamount\b", "AI Significance puffer", "use 'vital' or explain the priority"),
    (r"\bseamlessly\b", "AI Fluff adverb", "describe the actual mechanism"),
    (r"\bintricate\b", "AI Fluff adjective", "detail the specific complexity"),
    (r"\bvibrant\b", "AI Fluff adjective", "use specific descriptors"),
    (r"\bunderscore\b", "AI Analytical verb", "use 'highlight', 'show', or 'stress'"),
    (r"\bleverage\b", "AI Corporate verb", "use 'use', 'apply', or 'deploy'"),
    (r"\bin essence\b", "AI Padding phrase", "state the thought directly"),
]

OPENERS_ID = [
    "hal ini", "ini", "dalam", "selain itu", "dengan", "oleh karena itu",
    "oleh sebab itu", "namun", "akan tetapi", "adapun", "menurut", "sebagai"
]

OPENERS_EN = [
    "the", "this", "it", "in", "furthermore", "moreover", "additionally",
    "by", "with", "however", "therefore"
]

COMMON_SPEECH_VERBS_ID = {
    "ujar", "katanya", "ucap", "gumam", "bisik", "seru", "tukas",
    "balas", "sahut", "desah", "pekik", "tanya", "jawab", "tegas",
    "potong", "pungkas", "cibir", "dengus"
}

ABBREVIATIONS = {
    "dr.", "prof.", "ny.", "tn.", "dsb.", "dll.", "dkk.", "no.", "hal.",
    "s.d.", "i.e.", "e.g.", "mr.", "mrs.", "ms.", "vs.", "etc.", "approx."
}
