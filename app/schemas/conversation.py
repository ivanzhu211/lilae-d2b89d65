from pydantic import BaseModel


class ConversationScoreRequest(BaseModel):
    expected: str
    response: str
    theme: str | None = None


class ConversationScoreResponse(BaseModel):
    score: int
    grammar_score: int
    vocabulary_score: int
    relevance_score: int
    matched_terms: list[str]


class ConversationScenarioResponse(BaseModel):
    id: int
    language_code: str
    theme: str
    category: str
    summary: str
    difficulty_tier: int
    node_count: int

