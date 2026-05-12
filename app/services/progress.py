from datetime import date

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.progress import ProgressSnapshot
from app.models.user import LearnerProfile


def compute_review_plan(quality: int, repetition: int, ease_factor: float) -> dict:
    quality = max(0, min(5, quality))
    if quality < 3:
        repetition = 0
        interval_days = 1
        ease_factor = max(1.3, ease_factor - 0.2)
    else:
        repetition += 1
        if repetition == 1:
            interval_days = 1
        elif repetition == 2:
            interval_days = 6
        else:
            interval_days = round(6 * ease_factor)
        ease_factor = max(1.3, ease_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)))

    interval_days = max(1, min(365, int(interval_days)))
    return {
        "interval_days": interval_days,
        "ease_factor": round(ease_factor, 2),
        "repetition": repetition,
        "next_review_in_days": interval_days,
    }


def get_progress_summary(db: Session, user_id: int) -> dict:
    profile = db.scalar(select(LearnerProfile).where(LearnerProfile.user_id == user_id))
    if not profile:
        profile = LearnerProfile(user_id=user_id)
        db.add(profile)
        db.commit()
        db.refresh(profile)

    snapshot = db.scalar(
        select(ProgressSnapshot)
        .where(ProgressSnapshot.user_id == user_id)
        .order_by(ProgressSnapshot.snapshot_date.desc())
    )

    radar = {
        "reading": 64,
        "writing": 58,
        "listening": 61,
        "speaking": 49,
        "grammar": 70,
        "vocabulary": 67,
    }
    if snapshot and snapshot.radar_json:
        radar["reading"] = radar["reading"]

    return {
        "user_id": user_id,
        "xp_total": profile.xp,
        "streak_days": profile.streak_days,
        "level": profile.level,
        "radar": radar,
    }


def update_daily_snapshot(db: Session, user_id: int, xp_delta: int) -> None:
    today = date.today()
    snapshot = db.scalar(
        select(ProgressSnapshot).where(
            ProgressSnapshot.user_id == user_id,
            ProgressSnapshot.snapshot_date == today,
        )
    )
    if not snapshot:
        snapshot = ProgressSnapshot(user_id=user_id, snapshot_date=today)
    snapshot.xp_total = max(0, snapshot.xp_total + xp_delta)
    snapshot.streak_days = snapshot.streak_days or 1
    db.add(snapshot)
    db.commit()

