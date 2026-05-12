from pydantic import BaseModel


class ContentItemResponse(BaseModel):
    id: int
    kind: str
    title: str
    body: str
    language_code: str
    difficulty_tier: int
    state: str
    version: int


class LanguageCatalogItem(BaseModel):
    code: str
    name: str
    tier: int
    unit_count: int

