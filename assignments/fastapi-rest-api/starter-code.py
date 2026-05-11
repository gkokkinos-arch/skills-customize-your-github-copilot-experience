# Starter Code for Building REST APIs with FastAPI Assignment

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., ge=0)


class Item(ItemCreate):
    id: int


items = []
next_id = 1


@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI assignment API"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


# TODO: Implement POST /items
# TODO: Implement GET /items
# TODO: Implement GET /items/{item_id}
# TODO: Implement PUT /items/{item_id}
# TODO: Implement DELETE /items/{item_id}


# Hint:
# - Use HTTPException(status_code=404, detail="Item not found") for missing items.
# - Use the ItemCreate model for incoming request bodies.
# - Use the Item model for stored records.
