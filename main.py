from turtle import title

from fastapi import FastAPI
from fastapi.params import Body


app = FastAPI()


@app.get("/")
def root():
    return {"message": "Welcome to my first work api"}


@app.get("/posts")
def get_posts():
    return {"data": "This is our work"}


@app.post("/createpost")
def create_post(payload: dict = Body(...)):
    print(payload)
    return {"new_post": f"title: {payload['title']}. content: {payload['content']}"}
