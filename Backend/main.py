from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

class Fruit(BaseModel):
    name : str

class FruitList(BaseModel):
    fruits: List[Fruit]

app = FastAPI()

origins = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

memorydb={'fruits': []}

@app.get("/fruits", response_model=FruitList)
async def get_fruits():
    return FruitList(fruits=memorydb['fruits'])

@app.post("/fruits", response_model=Fruit)
async def add_fruit(fruit: Fruit):
    memorydb['fruits'].append(fruit)
    return fruit
