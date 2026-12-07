from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Generator
from .schemas import Registr, RegistrResponse, UpdateUsername
from ..database import engine
from . import service
from .models import User
from .service import get_current_user
from .service import get_db

usersRouter = APIRouter(
    prefix="/api",
    tags=["users"]
)

def get_db() -> Generator[Session, None, None]:
  with Session(engine) as session:
    yield session

@usersRouter.post("/users/register", response_model=RegistrResponse, status_code=201)
def register_new_user(user_data: Registr, db: Session = Depends(get_db)):
    try:
       return service.new_user(db=db, user_data=user_data)
    except service.UserAlreadyExistsError as e:
       raise HTTPException(status_code=409, detail="Пользователь уже существует")


@usersRouter.get("/users/me")
def get_my_profile(current_user = Depends(get_current_user)):
    return current_user

@usersRouter.patch("/users/me")
def update_username(user_data: UpdateUsername, current_user = Depends(get_current_user), db = Depends(get_db)):
   existing = db.query(User).filter(User.username == user_data.username).first()
   if existing and existing.id != current_user.id:
      raise HTTPException(status_code=409, detail="Это имя занято")

   user_in_db = db.merge(current_user)
   user_in_db.username = user_data.username
   db.commit()
   db.refresh(user_in_db)
   
   return {"message": "Имя успешно обновлено"}
