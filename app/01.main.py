from fastapi import FastAPI , Response , status , HTTPException
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
import time

app = FastAPI() 

class Post(BaseModel):
    title : str 
    content : str 
    published : bool = True

while True:
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="fastapi_post1",
            user="postgres",
            password="Pass@1234",
            cursor_factory=RealDictCursor
        )
        cursor = conn.cursor()
        print("DataBase Connection was Successful")
        break
    except Exception as error:
        print("Connecting to DataBase failed")
        print("Error ",error)
        # it will wait for 2 seconds before trying to connect to the database again if it fails to connect
        time.sleep(2)

@app.get("/posts")
def get_posts():
    cursor.execute("SELECT * FROM posts")
    posts = cursor.fetchall()
    return {"data": posts}

@app.get("/posts/{id}")
def get_post_id(id:int):
    # will accessng the querry parameter the psycopg2 will except te tuple and we have to convert the id to string because it is in int format and the querry parameter is in string format
    cursor.execute("SELECT * FROM posts WHERE id = %s",(str(id),))
    post = cursor.fetchone()
    if post:
        return {"data" : post}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} was not found")

@app.post("/posts",status_code=status.HTTP_201_CREATED)
def create_posts(post: Post):
    cursor.execute("INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING *",(post.title, post.content, post.published))
    new_post = cursor.fetchone()
    conn.commit()
    return {"data" : new_post}

@app.delete("/posts/{id}",status_code=status.HTTP_200_OK)
def delete_post(id: int):
    cursor.execute("DELETE FROM posts WHERE id = %s RETURNING *", (str(id),))
    deleted_post = cursor.fetchone()
    conn.commit()
    if not deleted_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} was not found")
    return {"data": deleted_post}

@app.put("/posts/{id}" ,status_code=status.HTTP_200_OK)
def update_post(id: int, post: Post):
    cursor.execute("UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *", (post.title, post.content, post.published, str(id)))
    updated_post = cursor.fetchone()
    conn.commit()
    if not updated_post:    
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} was not found")
    return {"data": updated_post}





