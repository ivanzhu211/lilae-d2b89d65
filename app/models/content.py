from enum import Enum

from sqlalchemy import Enum as SAEnum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class ContentKind(str, Enum):
    vocabulary = "vocabulary"
    phrase = "phrase"
    grammar_rule = "grammar_rule"
    example_sentence = "example_sentence"
    phonetic_transcription = "phonetic_transcription"
    media = "media"


class ContentState(str, Enum):
    draft = "draft"
    published = "published"
    unpublished = "unpublished"


class ContentItem(TimestampMixin, Base):
    __tablename__ = "content_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kind: Mapped[ContentKind] = mapped_column(SAEnum(ContentKind), nullable=False)
    title: Mapped[str] = mapped_column(String(128), nullable=False)
    body: Mapped[str] = mapped_column(Text, default="", nullable=False)
    language_code: Mapped[str] = mapped_column(String(16), index=True, nullable=False)
    difficulty_tier: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    state: Mapped[ContentState] = mapped_column(SAEnum(ContentState), default=ContentState.draft, nullable=False)
    version: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    created_by_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)


class ConversationScenario(TimestampMixin, Base):
    __tablename__ = "conversation_scenarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    language_code: Mapped[str] = mapped_column(String(16), index=True, nullable=False)
    theme: Mapped[str] = mapped_column(String(128), nullable=False)
    category: Mapped[str] = mapped_column(String(64), nullable=False)
    summary: Mapped[str] = mapped_column(Text, default="", nullable=False)
    difficulty_tier: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    nodes: Mapped[list["ConversationNode"]] = relationship(back_populates="scenario", cascade="all, delete-orphan")


class ConversationNode(TimestampMixin, Base):
    __tablename__ = "conversation_nodes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    scenario_id: Mapped[int] = mapped_column(ForeignKey("conversation_scenarios.id"), nullable=False)
    node_key: Mapped[str] = mapped_column(String(64), nullable=False)
    prompt: Mapped[str] = mapped_column(Text, nullable=False)
    choices_json: Mapped[str] = mapped_column(Text, default="[]", nullable=False)
    expected_patterns_json: Mapped[str] = mapped_column(Text, default="[]", nullable=False)

    scenario: Mapped[ConversationScenario] = relationship(back_populates="nodes")

