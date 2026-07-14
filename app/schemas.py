from pydantic import BaseModel , ConfigDict, EmailStr
from datetime import datetime 
from typing import Optional
from pydantic.types import conint

class Post(BaseModel):
    pass

class PostBase(BaseModel):
    title : str 
    content : str 
    published : bool = True

class PostCreate(PostBase):
    pass 

class UserResponse(BaseModel):
    # pydantic will not be able to read the data from the object because the data is in the form of the object and not in the form of the dictionary so we have to tell the pydantic model that it can read the data from the object as well by setting the orm_mode to True in the config class and we can also use the from_attributes to tell the pydantic model that it can read the
    model_config = ConfigDict(from_attributes=True)

    id : int
    email : EmailStr 
    created_at : datetime

class PostResponse(PostBase):
    model_config = ConfigDict(from_attributes=True)

    id : int
    # title : str 
    # content : str
    # published : bool 
    # instead of writing the above code we can inherit the PostBase class and we can add the id and created_at fields to the PostResponse class and we can also set the orm_mode to True in the config class to tell the pydantic model that it can read the data from the object as well
    created_at : datetime
    # pydantic models only know how to read the data from the dictionary and not from the object 
    # so we have to tell the pydantic model that it can read the data from the object as well by setting the orm_mode to True in the config class
    owner_id : int
    owner : UserResponse   


class PostOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    Post : PostResponse 
    votes : int


class UserCreate(BaseModel):
    email : EmailStr
    password : str 


class UserLogin(BaseModel):
    email : EmailStr
    password : str 


class Token(BaseModel):
    access_token : str
    token_type : str  

class TokenData(BaseModel):
    id : Optional[int] = None 


class Vote(BaseModel):
    post_id : int 
    dir : conint(ge=0, le=1)  # conint is a pydantic type that is used to validate the integer values and le is used to specify the maximum value of the integer and ge is used to specify the minimum value of the integer
