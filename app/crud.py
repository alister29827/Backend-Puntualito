from sqlalchemy.orm import Session
import models, schemas
from typing import Optional
from sqlalchemy.exc import IntegrityError

def get_user_by_code(db: Session, code: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.code == code).first()

def get_user_by_username(db: Session, username: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, user: schemas.UserCreate) -> models.User:
    db_user = models.User(
        username=user.username,
        code=user.code,
        password=user.password,
        full_name=user.full_name
    )
    db.add(db_user)
    try:
        db.commit()
        db.refresh(db_user)
        return db_user
    except IntegrityError:
        db.rollback()
        return None

def create_attendance(db: Session, user_id: int, attendance: schemas.AttendanceCreate) -> models.Attendance:
    db_attendance = models.Attendance(
        user_id=user_id,
        type=attendance.type,
        note=attendance.note,
        timestamp=attendance.timestamp
    )
    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)
    return db_attendance


def create_adjustment(db: Session, user_id: int, adjustment: schemas.AdjustmentCreate) -> models.Adjustment:
    db_adjustment = models.Adjustment(
        user_id=user_id,
        fecha=adjustment.fecha,
        minutos=adjustment.minutos,
        motivo=adjustment.motivo
    )
    db.add(db_adjustment)
    db.commit()
    db.refresh(db_adjustment)
    return db_adjustment

def get_adjustments_by_user_and_date(db: Session, user_id: int, fecha: str):
    return db.query(models.Adjustment).filter(models.Adjustment.user_id == user_id, models.Adjustment.fecha == fecha).all()
