from fastapi import FastAPI
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float


app = FastAPI()

@app.post("/items/")
async def create_item(item: Item):
    return f"El item {item.name}, es {item.description}, cuesta {item.price} y tiene un impuesto de {item.tax}"

@app.get("/")
async def hello_world():
    return "Hello World!"

@app.get("/api/v1/items/{item_id}")
async def read_item(item_id:int):
    return {"item_id": item_id}