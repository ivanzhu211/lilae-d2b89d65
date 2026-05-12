import json
from datetime import date

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.content import ContentItem, ContentKind, ContentState, ConversationNode, ConversationScenario
from app.models.progress import ProgressSnapshot
from app.models.user import LearnerProfile, Role, User


LANGUAGES = [
    ("ar", "Arabic", 4),
    ("de", "German", 2),
    ("en", "English", 1),
    ("es", "Spanish", 1),
    ("fr", "French", 1),
    ("ja", "Japanese", 4),
    ("ko", "Korean", 3),
    ("zh", "Mandarin Chinese", 4),
]


def seed_database() -> None:
    db: Session = SessionLocal()
    try:
        user_count = db.scalar(select(func.count()).select_from(User)) or 0
        if user_count == 0:
            learner = User(
                username="learner_one",
                password_hash=hash_password("welcome123"),
                role=Role.learner,
            )
            admin = User(
                username="content_admin",
                password_hash=hash_password("admin123"),
                role=Role.content_admin,
            )
            sys_admin = User(
                username="system_admin",
                password_hash=hash_password("sysadmin123"),
                role=Role.system_admin,
            )
            db.add_all([learner, admin, sys_admin])
            db.commit()
            db.refresh(learner)

            profile = LearnerProfile(
                user_id=learner.id,
                cefr_level="A2",
                learning_goals="Build offline conversation confidence.",
                availability_json=json.dumps({"weekdays": ["19:00", "20:00"]}),
                preferences_json=json.dumps(
                    {"reading": True, "writing": True, "listening": True, "speaking": True, "grammar": True, "vocabulary": True}
                ),
                custom_fields_json=json.dumps({"curriculum_track": "starter"}),
                display_name_encrypted="learn-er".replace("-", ""),
            )
            db.add(profile)

            content_items = [
                ContentItem(
                    kind=ContentKind.vocabulary,
                    title="Coffee",
                    body="A daily-use noun for hot drinks.",
                    language_code="en",
                    difficulty_tier=1,
                    state=ContentState.published,
                    created_by_user_id=admin.id,
                ),
                ContentItem(
                    kind=ContentKind.grammar_rule,
                    title="Polite questions",
                    body="Use a soft question form to ask for clarification.",
                    language_code="en",
                    difficulty_tier=1,
                    state=ContentState.draft,
                    created_by_user_id=admin.id,
                ),
            ]
            db.add_all(content_items)

            scenario = ConversationScenario(
                language_code="en",
                theme="cafe_ordering",
                category="daily_life",
                summary="Order a drink and clarify the size.",
                difficulty_tier=1,
            )
            db.add(scenario)
            db.commit()
            db.refresh(scenario)
            db.add_all(
                [
                    ConversationNode(
                        scenario_id=scenario.id,
                        node_key="start",
                        prompt="Greet the barista and ask for the menu.",
                        choices_json=json.dumps(["Hello", "I want the menu", "Coffee please"]),
                        expected_patterns_json=json.dumps(["hello", "menu", "coffee"]),
                    ),
                    ConversationNode(
                        scenario_id=scenario.id,
                        node_key="size",
                        prompt="Ask for the drink size.",
                        choices_json=json.dumps(["small", "medium", "large"]),
                        expected_patterns_json=json.dumps(["small", "medium", "large"]),
                    ),
                ]
            )

            db.add(
                ProgressSnapshot(
                    user_id=learner.id,
                    snapshot_date=date.today(),
                    xp_total=250,
                    streak_days=3,
                    radar_json=json.dumps(
                        {"reading": 64, "writing": 58, "listening": 61, "speaking": 49, "grammar": 70, "vocabulary": 67}
                    ),
                    notes="Seeded progress snapshot.",
                )
            )

            db.commit()
    finally:
        db.close()
