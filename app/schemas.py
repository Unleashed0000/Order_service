from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List, Annotated
from datetime import datetime
from decimal import Decimal


class OrderItemCreate(BaseModel):
    product_id: int
    quantity: Annotated[int, Field(strict=True, ge=1)]


class OrderItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    order_id: int
    product_id: int
    quantity: int
    price: Annotated[Decimal, Field(max_digits=10, decimal_places=2)]


class Product(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    quantity: int
    price: Annotated[Decimal, Field(max_digits=10, decimal_places=2)]


class Client(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    name: str
    address: Optional[str]


class Order(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    client_id: int
    created_at: datetime
    items: Optional[List[OrderItem]] = []
