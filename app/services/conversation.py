from collections import Counter
from difflib import SequenceMatcher


def score_conversation(expected: str, response: str, theme: str | None = None) -> dict:
    expected_terms = [term.strip(".,!? ").lower() for term in expected.split() if term.strip()]
    response_terms = [term.strip(".,!? ").lower() for term in response.split() if term.strip()]

    overlap = set(expected_terms) & set(response_terms)
    lexical_ratio = len(overlap) / max(1, len(set(expected_terms)))
    structure_ratio = SequenceMatcher(None, expected.lower(), response.lower()).ratio()
    response_counter = Counter(response_terms)
    grammar_score = round(35 + structure_ratio * 60)
    vocabulary_score = round(30 + lexical_ratio * 70)
    relevance_score = round(25 + min(1.0, len(overlap) / max(1, len(response_terms))) * 75)
    score = max(1, min(100, round((grammar_score + vocabulary_score + relevance_score) / 3)))

    if theme and theme.lower() in response.lower():
        relevance_score = min(100, relevance_score + 5)
        score = max(1, min(100, round((grammar_score + vocabulary_score + relevance_score) / 3)))

    return {
        "score": score,
        "grammar_score": max(1, min(100, grammar_score)),
        "vocabulary_score": max(1, min(100, vocabulary_score)),
        "relevance_score": max(1, min(100, relevance_score)),
        "matched_terms": sorted(overlap),
        "response_term_count": sum(response_counter.values()),
    }

