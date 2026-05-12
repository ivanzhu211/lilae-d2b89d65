from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, require_roles
from app.core.database import get_db
from app.models.content import ContentItem
from app.models.user import Role
from app.schemas.content import ContentItemResponse, LanguageCatalogItem


router = APIRouter()


@router.get("/items", response_model=list[ContentItemResponse])
def list_content(db: Session = Depends(get_db), user=Depends(get_current_user)) -> list[ContentItemResponse]:
    items = db.scalars(select(ContentItem).order_by(ContentItem.id.asc()).limit(20)).all()
    return [
        ContentItemResponse(
            id=item.id,
            kind=item.kind.value,
            title=item.title,
            body=item.body,
            language_code=item.language_code,
            difficulty_tier=item.difficulty_tier,
            state=item.state.value,
            version=item.version,
        )
        for item in items
    ]


@router.get("/languages", response_model=list[LanguageCatalogItem])
def language_catalog(user=Depends(get_current_user)) -> list[LanguageCatalogItem]:
    return [
        LanguageCatalogItem(code="ar", name="Arabic", tier=4, unit_count=18),
        LanguageCatalogItem(code="de", name="German", tier=2, unit_count=24),
        LanguageCatalogItem(code="en", name="English", tier=1, unit_count=30),
        LanguageCatalogItem(code="es", name="Spanish", tier=1, unit_count=28),
        LanguageCatalogItem(code="fr", name="French", tier=1, unit_count=28),
        LanguageCatalogItem(code="ja", name="Japanese", tier=4, unit_count=16),
        LanguageCatalogItem(code="ko", name="Korean", tier=3, unit_count=18),
        LanguageCatalogItem(code="zh", name="Mandarin Chinese", tier=4, unit_count=18),
    ]

