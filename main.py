
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Product Model
class Product(BaseModel):
    product_id: int
    name: str
    price: float
    stock: int


# Order Model
class Order(BaseModel):
    customer_id: int
    product_id: int
    quantity: int


# Temporary Product Database
products = [
    Product(product_id=101, name="iPhone 16", price=75000, stock=10),
    Product(product_id=102, name="Samsung S24", price=65000, stock=15),
    Product(product_id=103, name="Laptop", price=55000, stock=8)
]

# Temporary Order Database
orders = []


# 1. GET - View all products
@app.get("/products")
def get_products():
    return products


# 2. GET - Search products
@app.get("/products/search")
def search_products(name: str):
    result = [
        p for p in products
        if name.lower() in p.name.lower()
    ]

    return result


# 3. GET - View product by ID
@app.get("/products/{id}")
def get_product(id: int):
    for p in products:
        if p.product_id == id:
            return p

    raise HTTPException(status_code=404,
                        detail="Product not found")


# 4. POST - Add a new product
@app.post("/products")
def add_product(product: Product):
    for p in products:
        if p.product_id == product.product_id:
            raise HTTPException(status_code=400,
                                detail="Product already exists")

    products.append(product)

    return {
        "message": "Product added successfully",
        "product": product
    }


# 5. POST - Place an order
@app.post("/orders")
def place_order(order: Order):

    if order.quantity <= 0:
        raise HTTPException(status_code=400,
                            detail="Quantity must be positive")

    for p in products:
        if p.product_id == order.product_id:

            if p.stock < order.quantity:
                raise HTTPException(status_code=400,
                                    detail="Insufficient stock")

            p.stock -= order.quantity

            new_order = {
                "order_id": len(orders) + 501,
                "customer_id": order.customer_id,
                "product_id": order.product_id,
                "quantity": order.quantity,
                "status": "Confirmed"
            }

            orders.append(new_order)

            return {
                "message": "Order placed successfully",
                "order": new_order
            }

    raise HTTPException(status_code=404,
                        detail="Product not found")


# 6. GET - View all orders
@app.get("/orders")
def get_orders():
    return orders


# 7. GET - View order by ID
@app.get("/orders/{id}")
def get_order(id: int):
    for order in orders:
        if order["order_id"] == id:
            return order

    raise HTTPException(status_code=404,
                        detail="Order not found")


# 8. DELETE - Cancel an order
@app.delete("/orders/{id}")
def cancel_order(id: int):

    for order in orders:
        if order["order_id"] == id:

            if order["status"] == "Cancelled":
                raise HTTPException(status_code=400,
                                    detail="Order already cancelled")

            for p in products:
                if p.product_id == order["product_id"]:
                    p.stock += order["quantity"]
                    break

            order["status"] = "Cancelled"

            return {
                "message": "Order cancelled successfully",
                "order": order
            }

    raise HTTPException(status_code=404,
                        detail="Order not found")
