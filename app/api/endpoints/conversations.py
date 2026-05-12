from fastapi import APIRouter, Depends
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db
from app.models.content import ConversationScenario
from app.schemas.conversation import (
    ConversationScenarioResponse,
    ConversationScoreRequest,
    ConversationScoreResponse,
)
from app.services.conversation import score_conversation


router = APIRouter()


@router.post("/score", response_model=ConversationScoreResponse)
def score(payload: ConversationScoreRequest, user=Depends(get_current_user)) -> ConversationScoreResponse:
    result = score_conversation(payload.expected, payload.response, payload.theme)
    return ConversationScoreResponse(
        score=result["score"],
        grammar_score=result["grammar_score"],
        vocabulary_score=result["vocabulary_score"],
        relevance_score=result["relevance_score"],
        matched_terms=result["matched_terms"],
    )


@router.get("/scenarios", response_model=list[ConversationScenarioResponse])
def list_scenarios(db: Session = Depends(get_db), user=Depends(get_current_user)) -> list[ConversationScenarioResponse]:
    scenarios = db.scalars(select(ConversationScenario).order_by(ConversationScenario.id.asc()).limit(10)).all()
    return [
        ConversationScenarioResponse(
            id=scenario.id,
            language_code=scenario.language_code,
            theme=scenario.theme,
            category=scenario.category,
            summary=scenario.summary,
            difficulty_tier=scenario.difficulty_tier,
            node_count=len(scenario.nodes),
        )
        for scenario in scenarios
    ]

