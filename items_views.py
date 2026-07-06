from typing import Annotated

from fastapi import APIRouter,Path
#TODO APIRouter - это такая прослойка , которая позволяет нам мы делаем отдельное пространство имен и пока не подключаем маршруты

router = APIRouter(prefix="/items")# в префиксе указывается общий путь до страницы (один во всех get()'/items/{id}'

@router.get('/')
def items():
    return {
        "Items_1",
        "Items_2",
        "Items_3",
    }

@router.get('/{id}')
def get_items_id(id:Annotated[int,Path(...,ge=1,lt=55)]):
    return {
        "id": id
    }