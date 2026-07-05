import uvicorn
from fastapi import FastAPI, Path
from pydantic import BaseModel, EmailStr
from typing import Annotated

app = FastAPI()

class CreateUser(BaseModel):
    email:EmailStr

@app.get("/")
def hello():
    return "hello"

@app.get('/items/{id}')
def get_items_id(id:Annotated[int,Path(...,ge=1,lt=55)]):
    return {
        "id": id
    }
@app.get("/email/")
def email(user:CreateUser):
    return {"Пользователь":user.email}
if __name__ == '__main__':
    uvicorn.run("main:app")