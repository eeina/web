from sqlalchemy.orm import Session
from typing import Optional
import models, schemas


# ── Users ─────────────────────────────────────────────────────────────────────

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate, hashed_password: str):
    db_user = models.User(username=user.username, email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


# ── Categories ────────────────────────────────────────────────────────────────

def get_categories(db: Session, user_id: int):
    return db.query(models.Category).filter(models.Category.user_id == user_id).all()

def get_category(db: Session, cat_id: int, user_id: int):
    return db.query(models.Category).filter(models.Category.id == cat_id, models.Category.user_id == user_id).first()

def create_category(db: Session, cat: schemas.CategoryCreate, user_id: int):
    db_cat = models.Category(**cat.model_dump(), user_id=user_id)
    db.add(db_cat)
    db.commit()
    db.refresh(db_cat)
    return db_cat

def delete_category(db: Session, cat: models.Category):
    db.delete(cat)
    db.commit()


# ── Tasks ─────────────────────────────────────────────────────────────────────

def get_tasks(db: Session, user_id: int, status: Optional[str] = None, priority: Optional[str] = None, category_id: Optional[int] = None):
    q = db.query(models.Task).filter(models.Task.user_id == user_id)
    if status == "done":
        q = q.filter(models.Task.done == True)
    elif status == "active":
        q = q.filter(models.Task.done == False)
    if priority:
        q = q.filter(models.Task.priority == priority)
    if category_id:
        q = q.filter(models.Task.category_id == category_id)
    return q.order_by(models.Task.created_at.desc()).all()

def get_task(db: Session, task_id: int, user_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id, models.Task.user_id == user_id).first()

def create_task(db: Session, task: schemas.TaskCreate, user_id: int):
    db_task = models.Task(**task.model_dump(), user_id=user_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def update_task(db: Session, task: models.Task, updates: schemas.TaskUpdate):
    for field, value in updates.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task: models.Task):
    db.delete(task)
    db.commit()
