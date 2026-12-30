# FastAPI Backend Starter

A small, clean **FastAPI** REST API sample showing how I structure backend services: JWT authentication, a MySQL database layer with SQLAlchemy, Pydantic schemas, and routers split by resource.

> **Portfolio sample.** This is original sample code written to demonstrate the skills I used as a Junior Backend Developer at Smart TechOne, Islamabad (Jan–Mar 2026) — FastAPI/Laravel REST APIs, MySQL, Firebase, authentication, and third-party API integrations. It contains no employer or client code, data, or credentials.

## Features

- User registration and login with **JWT** access tokens
- Password hashing with **bcrypt** (via passlib)
- **MySQL** persistence through SQLAlchemy ORM (SQLite fallback for local demo)
- Protected routes (`/users/me`, task CRUD scoped to the logged-in user)
- Pydantic request/response schemas with validation
- Environment-based configuration (`.env`, see `.env.example`)
- Interactive API docs at `/docs` (Swagger UI) out of the box

## Project structure

```
fastapi-backend-starter/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
└── app/
    ├── __init__.py
    ├── main.py        # FastAPI app, router registration
    ├── config.py      # settings from environment
    ├── database.py    # SQLAlchemy engine/session (MySQL)
    ├── models.py      # User, Task tables
    ├── schemas.py     # Pydantic schemas
    ├── security.py    # password hashing + JWT
    ├── deps.py        # get_current_user dependency
    └── routers/
        ├── __init__.py
        ├── auth.py    # /auth/register, /auth/login
        └── tasks.py   # /tasks CRUD (authenticated)
```

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # edit DATABASE_URL / SECRET_KEY
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs and try:

1. `POST /auth/register` — create a user
2. `POST /auth/login` — get a JWT access token
3. Authorise in Swagger UI with the token, then use `/tasks`

For a zero-setup demo, leave `DATABASE_URL` unset and it falls back to a local SQLite file. For MySQL:

```
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/app_db
```

## Author

**Usman Ishaq** — [LinkedIn](https://www.linkedin.com/in/usman-ishaq-43179b255/) · usmanishaq1611@gmail.com
