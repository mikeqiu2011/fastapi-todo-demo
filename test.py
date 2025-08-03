from fastapi import FastAPI
from pydantic import BaseModel

api = FastAPI()


# GET, POST, PUT, DELETE

@api.get("/")
def index():
    return {"message": "Hello FastAPI!"}


