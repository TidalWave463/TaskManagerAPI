from pwdlib import PasswordHash
from sqlalchemy import select, update
from sqlalchemy.orm import Session
from ..users.models import User
from .models import Auth
from .schemas import Authentication, CheckUser
import secrets
from typing import Generator
from ..database import engine


password_hash = PasswordHash.recommended()

class NoUserDetected(Exception):
    pass

def get_db() -> Generator[Session, None, None]:
  with Session(engine) as session:
    yield session

def get_password_hash(password: str) -> str:
    return password_hash.hash(password)

def get_token_hash(token: str) -> str:
    return password_hash.hash(token)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)

def authenticate_user(db: Session, username: str, password: str) -> User:
    stmt = select(User).where(User.username == username)
    user = db.scalar(stmt)

    if not user or not verify_password(password, user.password):
        return None

    return user

def check_user_password(user_data: Authentication, db: Session) -> Auth:
    user = authenticate_user(db, user_data.username, user_data.password)

    if not user:
        raise NoUserDetected("Неверный логин или пароль")

    token = secrets.token_urlsafe(32)
    login_user = Auth(
        user_id=user.id,
        token_hash=get_token_hash(token),
    )
    db.add(login_user)
    db.commit()
    db.refresh(login_user)

    return login_user, token



