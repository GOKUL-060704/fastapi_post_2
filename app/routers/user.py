from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session 
from .. import models , schemas , utils
from ..database import get_db

router = APIRouter(
    prefix="/auth",
    tags=["Users"]
)   

@router.post("/users",status_code=status.HTTP_201_CREATED,response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    if not user.email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email is required") 
    if not user.password:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Password is required") 
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists")

    # hashing password before storing it in the database for security reasons because if we store the password in plain text then if someone gets access to the database then they can see the password of all the users and they can use it to login to the application and they can also use it to login to other applications if the user has used the same password for other applications as well so it is always recommended to hash the password before storing it in the database and we can use the passlib library to hash the password and we can use the bcrypt algorithm to hash the password because it is a strong hashing algorithm and it is also slow which makes it more secure against brute force attacks
    hashed_password = utils.hash(user.password)
    user.password = hashed_password

    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/users/{id}",status_code=status.HTTP_200_OK,response_model=schemas.UserResponse)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with id {id} was not found")
    return user 