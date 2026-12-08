 FastAPI + SQLAlchemy Backend

A scalable backend REST API built with **FastAPI** and **SQLAlchemy** ORM.

---

## 📁 Project Structure

```text
project-root/
├── db/
│   ├── __init__.py
│   ├── session.py       # Database connection engine & SessionLocal setup
│   ├── models.py        # SQLAlchemy ORM models (database tables)
│   └── init_db.py       # Script to initialize and create database tables
├── main.py              # FastAPI application entry point & routes
├──
└── README.md            # Project documentation
```
