from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    id: int
    name: str
    email: str

class Product(BaseModel):
    id: int
    name: str
    price: float

class Order(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int

@app.get("/users/")
async def get_users():
    return [{"id": 1, "name": "John Doe", "email": "john@example.com"}]

@app.get("/products/")
async def get_products():
    return [{"id": 1, "name": "Product 1", "price": 10.99}]

@app.get("/orders/")
async def get_orders():
    return [{"id": 1, "user_id": 1, "product_id": 1, "quantity": 2}]

@app.post("/users/")
async def create_user(user: User):
    return user

@app.post("/products/")
async def create_product(product: Product):
    return product

@app.post("/orders/")
async def create_order(order: Order):
    return order
```

Bu kod FastAPI yordamida avtomatik dokumentatsiyali API yaratadi. APIda quyidagi endpointlar mavjud:

- `/users/`: qo'shish uchun `/users/` va olish uchun `/users/` endpointlari mavjud.
- `/products/`: qo'shish uchun `/products/` va olish uchun `/products/` endpointlari mavjud.
- `/orders/`: qo'shish uchun `/orders/` va olish uchun `/orders/` endpointlari mavjud.

Endpointlar uchun avtomatik dokumentatsiya FastAPI tomonidan yaratiladi.
