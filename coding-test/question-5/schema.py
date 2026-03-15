from pydantic import BaseModel, Field
from typing import List

class Items(BaseModel):
    name:str
    price:float
    qty:int
    amount:float

class Receipt(BaseModel):
    store: str
    date: str = Field(description="The date of the purchase in YYYY-MM-DD format.")
    items: List[Items]
    sub: float
    tax: float
    total: float

