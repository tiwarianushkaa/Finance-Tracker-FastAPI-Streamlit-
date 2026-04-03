from sqlalchemy.orm import Session
from app.models.user_model import User
import hashlib


def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()


def create_user(db: Session, username: str, password: str, role: str):
    existing_user = db.query(User).filter(User.username == username).first()

    if existing_user:
        raise Exception("User already exists")

    new_user = User(
        username=username,
        password=hash_password(password),
        role=role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def authenticate_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()

    if not user:
        return None

    if user.password != hash_password(password):
        return None

    return user