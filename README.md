#  Finance Tracker (Full Stack)

##  Live Links

*  Frontend: http://localhost:8501/
*  Backend API: https://finance-tracker-fastapi-streamlit.onrender.com/
*  Backend API docs: https://finance-tracker-fastapi-streamlit.onrender.com/docs

---

##  Project Overview

This is a full-stack **Finance Tracking System** built using:

* FastAPI (Backend)
* Streamlit (Frontend)
* SQLAlchemy (ORM)
* SQLite (Database)
* JWT Authentication
* RBAC (Role-Based Access Control)

Users can:

* Signup/Login
* Add transactions
* View, filter, sort data
* Get financial summaries
* Admin can delete transactions

---

##  Architecture

```
Frontend (Streamlit)
        ↓
FastAPI Routes
        ↓
Service Layer
        ↓
Database (SQLite)
```

---

##  Setup Instructions

### 1. Clone Repo

```bash
git clone https://github.com/tiwarianushkaa/finance-tracker
cd finance-tracker
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run Backend

```bash
uvicorn app.main:app --reload
```

---

### 5. Run Frontend

```bash
streamlit run frontend/app.py
```

---

##  Assumptions Made

* Each user manages their own transactions
* Two roles: `user` and `admin`
* Only admin can delete transactions
* Transactions have:

  * amount
  * category
  * type (income/expense)
* SQLite used for simplicity

---

##  How to Test

### 1. Signup

```
POST /auth/signup
```

### 2. Login

```
POST /auth/login
```

Copy token.

---

### 3. Use Token

```
Authorization: Bearer <token>
```

---

### 4. Test Features

| Feature    | Endpoint                    |
| ---------- | --------------------------- |
| Create     | POST /transactions/         |
| Pagination | GET /transactions/paginated |
| Sorting    | GET /transactions/sorted    |
| Analytics  | GET /transactions/summary   |
| Delete     | DELETE /transactions/{id}   |

---

## 📊 Features Implemented

*  JWT Authentication
*  Role-Based Access Control
*  CRUD Operations
*  Pagination
*  Sorting
*  Financial Analytics
*  Streamlit UI

---

##  Validation & Error Handling

* Input validation via Pydantic
* Proper HTTP status codes (401, 403, 404)
* Safe DB operations
* Handles invalid tokens

---

##  Code Quality

* Modular structure
* Separation of concerns
* Service layer abstraction
* Clean naming conventions

---

##  Future Improvements

* PostgreSQL integration
* Charts dashboard
* Export to CSV
* Unit testing
* Docker deployment

---

##  Conclusion

This project demonstrates backend architecture, API design, authentication, and real-world features like pagination, sorting, and analytics.
