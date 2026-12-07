from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.orm import Session
from .models import User
from .schemas import Registr
from ..auth.models import Auth
from datetime import datetime
from typing import Generator
from ..database import engine
from fastapi import HTTPException, Cookie, Depends
password_hash = PasswordHash.recommended()

def get_password_hash(password: str) -> str:
    return password_hash.hash(password)

def userchecker(db: Session, username):
    ab = select(User).where(User.username == username)
    return db.scalar(ab)

class UserAlreadyExistsError(Exception):
    pass

def new_user(user_data: Registr, db:Session):
   if userchecker(db, user_data.username):
       raise UserAlreadyExistsError()
   hash_password = get_password_hash(user_data.password)

   new_user = User(**user_data.model_dump(exclude={"password"}), password=hash_password)
   
   
   db.add(new_user)
   db.commit()
   db.refresh(new_user)
   
   return new_user.model_dump(exclude={"password"}


class NoUserDetected(Exception):
    pass


def get_user_by_session_token(db: Session, token_hash: str):
    session_record = db.query(Auth).filter(
        Auth.token_hash == token_hash
    ).first()
    
    if not session_record:
        raise NoUserDetected("Сессия не найдена")
    
    if session_record.expires_at < datetime.now():
        raise NoUserDetected("Срок действия сессии истёк")
        
    user = db.query(User).filter(User.id == session_record.user_id).first()
    if not user:
        raise NoUserDetected("Пользователь не найден")
        
    return user


def get_db() -> Generator[Session, None, None]:
  with Session(engine) as session:
    yield session

def get_current_user(session_token: str | None = Cookie(default=None),db: Session = Depends(get_db)):
    if not session_token:
        raise HTTPException (status_code=401, detail="Пользователь не авторизован")
    try:
        user = get_user_by_session_token(db=db, token_hash=session_token)
        if not user:
            raise HTTPException(status_code=401, detail="Недействительная сессия")    
        return user
    except NoUserDetected:
        raise HTTPException(
            status_code=401,
            detail="Ошибка проверки сессии"
        )
