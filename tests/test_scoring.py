from app.services.conversation import score_conversation


def test_scoring_returns_bounded_values():
    result = score_conversation("Hello I want coffee", "Hello, I want coffee please")
    assert 1 <= result["score"] <= 100
    assert result["matched_terms"]

