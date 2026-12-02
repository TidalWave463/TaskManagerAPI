from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from .schemas import Authentication, AuthenticationResponse
from .service import get_db
from . import service
from ..users.service import get_current_user

authRouter = APIRouter(
    prefix="/api",
    tags=["users"]
)


@authRouter.post("/users/login", response_model=AuthenticationResponse)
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


@authRouter.post("/users/logout", dependencies=[Depends(get_current_user)])
def logout(response: Response): 
    response.delete_cookie(key="session_token")
    return {"status": "Successful logout"}
    


