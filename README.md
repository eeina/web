# TASKS. — Full Stack To-Do App

A full-stack to-do web app built with **FastAPI + SQLite** backend and a pure HTML/CSS/JS frontend.

## Features

- 🔐 **User auth** — register, login, JWT tokens
- 📁 **Categories** — create color-coded categories to organize tasks
- 🎯 **Priority levels** — Low / Medium / High / Urgent
- 📅 **Due dates** — with overdue detection
- 🔍 **Filters** — by status, priority, category, or overdue
- 💾 **SQLite database** — persistent storage via SQLAlchemy

## Project Structure

```
todo-app/
├── backend/
│   ├── main.py          # FastAPI app & routes
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   ├── crud.py          # Database operations
│   ├── database.py      # DB connection
│   └── requirements.txt
└── frontend/
    └── index.html       # Single-file frontend
```

## Setup & Run

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

API runs at `http://localhost:8000`  
Docs at `http://localhost:8000/docs`

### Frontend

Just open `frontend/index.html` in your browser.  
Make sure the backend is running first.

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/auth/register` | Register new user |
| POST | `/auth/login` | Login, get JWT token |
| GET | `/auth/me` | Current user info |
| GET/POST | `/categories` | List / create categories |
| DELETE | `/categories/{id}` | Delete category |
| GET/POST | `/tasks` | List / create tasks |
| GET/PATCH/DELETE | `/tasks/{id}` | Get / update / delete task |

Query params for `GET /tasks`: `status`, `priority`, `category_id`
