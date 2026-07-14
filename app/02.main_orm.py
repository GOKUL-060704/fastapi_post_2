from fastapi import FastAPI , Response , status , HTTPException , Depends
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from .database import engine , get_db
from . import models , schemas , utils
from sqlalchemy.orm import Session 
from typing import List


#  the below code helps us to create the tables in the database if they do not exist already and it will not create new tables if they already exist and it will search for the table name and if it is not there it will create new table with the name posts_1
models.Base.metadata.create_all(bind=engine)

app = FastAPI()     

#  crud for the posts

@app.get("/posts",status_code=status.HTTP_200_OK,response_model=List[schemas.PostResponse])
def get_posts(db : Session = Depends(get_db)):
    posts = db.query(models.Post).all()
    print(posts)    
    # posts was the array of the post objects and we have to convert it to the list of dictionaries because the jsonable encoder can only encode the list of dictionaries and not the list of objects
    return posts

@app.get("/posts/{id}",status_code=status.HTTP_200_OK,response_model=schemas.PostResponse)
def get_post_id(id:int,db:Session = Depends(get_db)):
    # will accessng the querry parameter the psycopg2 will except te tuple and we have to convert the id to string because it is in int format and the querry parameter is in string format
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if post:
        return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} was not found")

@app.post("/posts",status_code=status.HTTP_201_CREATED,response_model=schemas.PostResponse)
def create_posts(post: schemas.PostCreate, db: Session = Depends(get_db)):
    db_post = models.Post(title=post.title, content=post.content, published=post.published)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

@app.delete("/posts/{id}",status_code=status.HTTP_200_OK,response_model=schemas.PostResponse)
def delete_post(id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} was not found")
    db.delete(post)
    db.commit()
    return post

@app.put("/posts/{id}" ,status_code=status.HTTP_200_OK,response_model=schemas.PostResponse)
def update_post(id: int, post: schemas.PostCreate, db: Session = Depends(get_db)):
    db_post = db.query(models.Post).filter(models.Post.id == id).first()
    print(db_post)
    if db_post:
        db_post.title = post.title
        db_post.content = post.content
        db_post.published = post.published
        db.commit()
        db.refresh(db_post)
    if not db_post:    
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} was not found")
    return db_post


#  crud for the users 

@app.post("/users",status_code=status.HTTP_201_CREATED,response_model=schemas.UserResponse)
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

@app.get("/users/{id}",status_code=status.HTTP_200_OK,response_model=schemas.UserResponse)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with id {id} was not found")
    return user 