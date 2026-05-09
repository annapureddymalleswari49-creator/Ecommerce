# 🛒 Django E-Commerce Platform

A full-stack multi-role e-commerce web application built using Django.  
This platform allows customers to browse products, add items to cart, and place orders, while sellers can manage their products through a dedicated dashboard. Administrators can monitor users, sellers, products, carts, and orders through the Django admin panel.

---

## 🚀 Features

### 👤 Customer
- User Registration & Login
- Secure Password Reset
- Browse Products
- Add Products to Cart
- Remove Items from Cart
- Place Orders
- View Shopping Experience with Responsive UI

### 🏪 Seller
- Seller Registration & Login
- Dedicated Seller Dashboard
- Add New Products
- Upload Product Images
- Manage Inventory
- View Listed Products

### 👑 Admin
- Manage Customers
- Manage Sellers
- Monitor Products
- Track Orders
- Full Platform Control via Django Admin Panel

---

## 🛠 Tech Stack

### Backend
- Python
- Django
- Django ORM

### Frontend
- HTML5
- CSS3
- Bootstrap 5

### Database
- SQLite3

### Other Tools
- Pillow (Image Upload Handling)

---

## 📂 Project Structure
ecommerce/
│
├── accounts/ # User authentication & account management
├── seller/ # Seller dashboard & product management
├── store/ # Product models & product display
├── orders/ # Cart & order management
├── templates/ # HTML templates
├── media/ # Uploaded product images
├── static/ # Static files
├── db.sqlite3
└── manage.py


---

## ⚙ Installation & Setup

### 1. Clone Repository

#bash
git clone <your-repository-url>
cd ecommerce

#Create Virtual Environment

python -m venv env

# Activate Virtual Environment

env\Scripts\activate

#Install Dependencies

pip install -r requirements.txt

#Run Migrations

python manage.py makemigrations
python manage.py migrate

#Create Superuser

python manage.py createsuperuser

#Start Server

python manage.py runserver

#Open browser:

http://127.0.0.1:8000/
