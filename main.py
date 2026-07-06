import uvicorn
from fastapi import FastAPI, Path
from pydantic import BaseModel, EmailStr
from typing import Annotated
from items_views import router as items_router
from users.views import router as users_router
app = FastAPI()
app.include_router(items_router,tags=["импорт функции из файла items_views"])#TODO регистрация роутера из items_views
app.include_router(users_router)



@app.get("/")
def hello():
    return "hello world"

@app.get("/hello")
def hello(name:str = "Александр"):
    name = name.title()
    return {"message": f"hello {name}"}





if __name__ == '__main__':
    uvicorn.run("main:app")