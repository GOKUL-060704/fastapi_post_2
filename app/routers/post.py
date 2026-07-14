from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session 
from .. import models , schemas , oauth
from ..database import get_db
from typing import List , Optional
from sqlalchemy import func
router = APIRouter(
    prefix="/social",
    tags=["Posts"]
)     

#  crud for the posts

# querry parameter
@router.get("/posts",status_code=status.HTTP_200_OK,response_model=List[schemas.PostOut])
# here limit is the querry parameter
def get_posts(db : Session = Depends(get_db),current_user: str = Depends(oauth.get_current_user),limit:int=10,skip:int=0,search:Optional[str]=""):
    print(current_user)
    # posts = db.query(models.Post).all()
    # posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all() 
    # offset will helps to skip the data based on the count from the top
    # the below quer will helps to get all the post which was created by the own user not all post
    # posts = db.query(models.Post).filter(models.Post.owner_id == current_user.id).all()
    # isouter is the left outer join and it will helps to get all the post even if there is no vote for that post and it will return null for the vote count for that post and group_by is used to group the post by the id and it will helps to get the count of the votes for each post
    results = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    print(results)   
    # posts was the array of the post objects and we have to convert it to the list of dictionaries because the jsonable encoder can only encode the list of dictionaries and not the list of objects
    return results

# path parameter
@router.get("/posts/{id}",status_code=status.HTTP_200_OK,response_model=schemas.PostOut)
def get_post_id(id:int,db:Session = Depends(get_db),current_user: str = Depends(oauth.get_current_user)):
    # will accessng the querry parameter the psycopg2 will except te tuple and we have to convert the id to string because it is in int format and the querry parameter is in string format
    # post = db.query(models.Post).filter(models.Post.id == id).first()
    post = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.id == id).first()
    if post:
        return post
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} was not found")

@router.post("/posts",status_code=status.HTTP_201_CREATED,response_model=schemas.PostResponse)
def create_posts(post: schemas.PostCreate, db: Session = Depends(get_db),current_user: str = Depends(oauth.get_current_user)):
    print(current_user)
    print(current_user.id)
    db_post = models.Post(title=post.title, content=post.content, published=post.published,owner_id=current_user.id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

@router.delete("/posts/{id}",status_code=status.HTTP_200_OK,response_model=schemas.PostResponse)
def delete_post(id: int, db: Session = Depends(get_db),current_user: str = Depends(oauth.get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} was not found")
    # The below condition will helps to check whether the current logged user are deleting .
    # it will helps to delete the own post
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to perform requested action")
    db.delete(post)
    db.commit()
    return post

@router.put("/posts/{id}" ,status_code=status.HTTP_200_OK,response_model=schemas.PostResponse)
def update_post(id: int, post: schemas.PostCreate, db: Session = Depends(get_db),current_user: str = Depends(oauth.get_current_user)):
    db_post = db.query(models.Post).filter(models.Post.id == id).first()
    print(db_post)
    if not db_post:    
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} was not found")
    # the below condition will helps to update the post by the particular user who loged in
    # it will hepl to update the own post
    if db_post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to perform requested action")
    db_post.title = post.title
    db_post.content = post.content
    db_post.published = post.published
    db.commit()
    db.refresh(db_post)
    return db_post
