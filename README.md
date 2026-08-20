# Stock Manager

A scalable inventory management REST API built with **FastAPI** and **PostgreSQL**.

Stock Manager allows users to manage their own products, authenticate securely, filter and search their inventory, upload product images, and generate inventory reports.

> 🚧 **Project status:** In development

---

## 🚀 Tech Stack

### Backend

* **Python**
* **FastAPI**
* **Uvicorn**
* **Pydantic**

### Database

* **PostgreSQL**
* **SQLAlchemy**
* **Alembic**
* **pgAdmin 4**

### Authentication & Security

* **JWT**
* **bcrypt**
* Password hashing
* Protected routes

### Files & Reports

* **Pillow** — image processing
* **ReportLab** — PDF generation
* **openpyxl** — Excel export

### Testing

* **pytest**
* **httpx**

---

## 📁 Project Structure

```text
stock-manager/
│
├── app/
│   ├── main.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── dependencies.py
│   │
│   ├── database/
│   │   ├── session.py
│   │   └── base.py
│   │
│   ├── models/
│   │
│   ├── schemas/
│   │
│   ├── repositories/
│   │
│   ├── services/
│   │
│   ├── routers/
│   │
│   └── utils/
│
├── tests/
│
├── uploads/
│   └── products/
│
├── exports/
│
├── alembic/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

The application follows a layered architecture:

```text
Router
   ↓
Service
   ↓
Repository
   ↓
SQLAlchemy
   ↓
PostgreSQL
```

This separation keeps the application maintainable and makes it easier to scale as new features are added.

---

## ✨ Features

### Authentication

* User registration
* Secure password hashing
* JWT authentication
* Protected routes
* Change password
* Password reset flow

### Product Management

Each authenticated user can manage their own products.

A product contains:

* Name
* Category
* Price
* Quantity
* Photo
* Owner

Available operations:

* Create a product
* List products
* Get a product
* Update a product
* Delete a product

### Filtering & Search

Products can be filtered by:

* Category
* Minimum price
* Maximum price
* Stock availability
* Name search

Pagination is also supported.

Example:

```text
GET /products?category=electronics&min_price=10&max_price=100&in_stock=true&search=keyboard&skip=0&limit=20
```

### Image Upload

Product images can be uploaded and processed using Pillow.

Images are resized to thumbnails and stored locally.

### PDF Reports

Generate a PDF product report containing information such as:

* Product name
* Category
* Price
* Quantity
* Product image

### Excel Export

Export inventory data to Excel using openpyxl.

Exports can use the same filters as the product listing.

---

## 🔐 Environment Variables

Create a `.env` file at the root of the project.

Example:

```env
DATABASE_URL=postgresql+psycopg://postgres:your_password@localhost:5432/stock_manager

SECRET_KEY=your_secret_key

ACCESS_TOKEN_EXPIRE_MINUTES=30
```

⚠️ **Never commit your `.env` file to GitHub.**

Use `.env.example` to show the required variables without exposing sensitive information.

---

## 🛠️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/stock-manager.git
cd stock-manager
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🗄️ Database Setup

Make sure PostgreSQL is installed and running.

Create a database called:

```text
stock_manager
```

You can manage the database using **pgAdmin 4**.

Configure the database connection in `.env`:

```env
DATABASE_URL=postgresql+psycopg://postgres:your_password@localhost:5432/stock_manager
```

---

## 🔄 Database Migrations

Initialize/update the database using Alembic.

Run:

```bash
alembic upgrade head
```

When models are modified, create a new migration:

```bash
alembic revision --autogenerate -m "describe your change"
```

Then apply it:

```bash
alembic upgrade head
```

---

## ▶️ Run the Application

Start the development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

### Swagger Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

### ReDoc

Open:

```text
http://127.0.0.1:8000/redoc
```

---

## 📌 API Endpoints

### Authentication

| Method | Endpoint           | Description                   |
| ------ | ------------------ | ----------------------------- |
| POST   | `/register`        | Register a user               |
| POST   | `/login`           | Login and receive JWT         |
| POST   | `/change-password` | Change password               |
| POST   | `/forgot-password` | Generate password reset token |
| POST   | `/reset-password`  | Reset password                |

### Products

| Method | Endpoint               | Description               |
| ------ | ---------------------- | ------------------------- |
| POST   | `/products`            | Create a product          |
| GET    | `/products`            | List products             |
| GET    | `/products/{id}`       | Get product details       |
| PUT    | `/products/{id}`       | Update a product          |
| DELETE | `/products/{id}`       | Delete a product          |
| POST   | `/products/{id}/photo` | Upload product photo      |
| GET    | `/products/{id}/pdf`   | Generate product PDF      |
| GET    | `/products/export`     | Export inventory to Excel |

---

## 🧪 Running Tests

Run all tests with:

```bash
pytest
```

For more detailed output:

```bash
pytest -v
```

---

## 🔒 Security

The project follows several security principles:

* Passwords are never stored in plain text.
* Authentication uses JWT.
* Protected endpoints require authentication.
* Users can only access their own products.
* Sensitive configuration is stored in environment variables.
* Uploaded files are validated before processing.
* `.env` is excluded from version control.

---

## 📈 Future Improvements

Possible future improvements include:

* Docker / Docker Compose
* Production deployment
* Cloud storage for images
* Email-based password reset
* Role-based access control
* Inventory alerts
* Product history
* Advanced reporting
* Automated CI/CD
* API rate limiting
* Monitoring and logging

---

## 🎯 Project Goal

The goal of Stock Manager is not only to provide an inventory management API, but also to demonstrate how to build a **clean, secure and scalable FastAPI backend**.

The project focuses on:

* REST API design
* Clean architecture
* Database management
* Authentication
* File handling
* Report generation
* Testing
* Maintainable backend development

---

## 👩‍💻 Author

**Rania KOUADRI AICHOUCH**

Built with **FastAPI + PostgreSQL**.
