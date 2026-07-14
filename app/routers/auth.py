from fastapi import APIRouter , Depends , HTTPException , status 
from sqlalchemy.orm import Session 
from ..database import get_db
from .. import models , schemas , utils , oauth
from fastapi.security.oauth2 import OAuth2PasswordRequestForm

router = APIRouter(tags=["Authentication"]) 


@router.post("/login",response_model=schemas.Token)
# def login(user_creds : schemas.UserLogin, db: Session = Depends(get_db)):
def login(user_creds: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Oayth2PasswordRequestForm is a class that is used to get the username and password from the request body and it is used to authenticate the user and it is used to create the token for the user and it is used to return the token to the user
    # email can be used as username and password can be used as password and it is used to authenticate the user and it is used to create the token for the user and it is used to return the token to the user
    #  user_creds it will accept only username and password and it will return the token to the user if the user is authenticated and it will return the error if the user is not authenticated
    user = db.query(models.User).filter(models.User.email == user_creds.username).first() 
    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid credentials") 
    if not utils.verify_password(user_creds.password, user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid credentials") 
    
    # create the token if the user is authenticated 
    access_token = oauth.create_access_token(data={"user_id": user.id,"email": user.email}) 
 
    return {"access_token": access_token , "token_type": "Bearer"} 
    
    
