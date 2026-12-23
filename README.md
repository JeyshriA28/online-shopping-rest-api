🛒 Online Shopping REST API using FastAPI
📌 Project Overview

This project is an Online Shopping REST API developed using Python and FastAPI.

It demonstrates how a frontend shopping application communicates with a backend through REST APIs.

Customers can view products, search for products, add new products, place orders, view orders, and cancel orders.

The backend processes customer requests and manages product and order information.

🚀 Technologies Used
Python
FastAPI
Pydantic
Uvicorn
REST API
Swagger UI
✨ Features
View all available products
Search products by name
View product details by ID
Add new products
Place customer orders
View all orders
View order details by ID
Cancel existing orders
Check product stock availability
Automatically update stock after placing or cancelling an order
📂 Project Structure
text
online-shopping-rest-api/
│
├── main.py
└── README.md

⚙️ Installation and Setup
1. Clone the repository
bash
git clone https://github.com/your-username/online-shopping-rest-api.git

2. Navigate to the project folder
bash
cd online-shopping-rest-api

3. Install required packages
bash
python -m pip install fastapi uvicorn

4. Run the application
bash
python -m uvicorn main:app --reload

5. Open Swagger UI

Visit:

http://127.0.0.1:8000
