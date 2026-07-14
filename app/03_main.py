from fastapi import FastAPI 
from .database import engine , get_db
from . import models 
from .routers import post , user ,auth , vote
from .config import settings

#  the below code helps us to create the tables in the database if they do not exist already and it will not create new tables if they already exist and it will search for the table name and if it is not there it will create new table with the name posts_1
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Social Medial APi")     

app.include_router(router=auth.router)
app.include_router(router=user.router)
app.include_router(router=post.router) 
app.include_router(router=vote.router)

