from fastapi import FastAPI

from .api import orders, products

app = FastAPI(title="Order Service API", version="1.0.0")


@app.get("/")
def read_root():
    return {"message": "Order Service API"}


app.include_router(orders.router, prefix="/orders", tags=["orders"]) 
app.include_router(products.router, prefix="/products", tags=["products"]) 
