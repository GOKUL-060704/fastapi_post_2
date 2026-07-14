from .database import Base
from sqlalchemy import Column, Integer, String, Boolean , ForeignKey
from sqlalchemy.sql.sqltypes import TIMESTAMP 
from sqlalchemy.sql.expression import text 
from sqlalchemy.orm import relationship


# schemas or pydantic class are used for structured the request and response
#  models or sqlalchemy class are used for creating the tables in the database and also for the querries to the database


class Post(Base):
    # in pgsql it wil search for the table name if i add new row it will not create new table it will search for the table name and if it is not there it will create new table with the name posts_1
    __tablename__ = "posts_1"

    id = Column(Integer, primary_key=True,nullable=False)
    title = Column(String(505),nullable=False)
    content = Column(String(505),nullable=False)
    published = Column(Boolean, server_default='TRUE', nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'), nullable=False) 

    owner_id = Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False) 

    # relation ship  it will hepls to automaticlly fetch the information in the database  aout the user and sent to resonse of the post along with the user
    owner = relationship("User")


class User(Base):
    __tablename__ = "users" 
    id = Column(Integer, primary_key=True,nullable=False ,autoincrement=True)
    email = Column(String(255), unique=True , nullable=False) 
    password = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'), nullable=False)  


class Vote(Base):
    __tablename__ = "votes"  
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    post_id = Column(Integer, ForeignKey("posts_1.id", ondelete="CASCADE"), primary_key=True)