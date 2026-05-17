from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

items_db = {
    1: {"name": "MacBook Pro", "price": 1999.99},
    2: {"name": "Wireless Mouse", "price": 49.99}
}

class Item(BaseModel):
    name: str
    price : float
    in_stuck : Optional[bool] = True
    
@app.get("/")
def read_root():
    return {"message" : "Welcome to my Python API!"}

@app.get("/items/{item_id}")
def read_item(item_id:int):
    if(item_id in items_db):
        return items_db[item_id]
    return {"error": "Item not found"}

@app.get("/items")
def getAllItems():
    return items_db

@app.post("/items")
def create_item(item:Item):
    new_id = max(items_db.keys())+1
    items_db[new_id] = item.dict()
    return {
        "message": "Item created Successfully",
        "id" : new_id,
        "data" : items_db[new_id]
    }