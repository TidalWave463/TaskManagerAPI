from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from typing import Generator
from .schemas import Authentication, AuthenticationResponse
from ..database import engine
from . import service

authRouter = APIRouter(
    prefix="/users",
    tags=["users"]
)

def get_db() -> Generator[Session, None, None]:
  with Session(engine) as session:
    yield session

@authRouter.post("/login", response_model=AuthenticationResponse)
def auth_user(response: Response, user_data: Authentication, db: Session = Depends(get_db)):
    try:
       auth_result = service.check_user_password(db=db, user_data=user_data)
       token_hash = auth_result.token_hash
       response.set_cookie(
        key="session_token",
        value=token_hash,
        max_age=3600 * 24,      
        httponly=True,         
        secure=True,            
        samesite="lax"          
    )
       return auth_result
    except service.NoUserDetected:
       raise HTTPException(status_code=401, detail="Неправильное имя пользователя или пароль")


@authRouter.post("/logout")
def logout(response: Response):
    response.delete_cookie(key="session_token")
    return {"status": "Successful logout"}