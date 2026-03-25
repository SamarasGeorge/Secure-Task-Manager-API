# User & Task Management API

A small FastAPI project that demonstrates:
- user registration and login
- JWT authentication
- task CRUD operations
- pagination and status filtering
- simple role handling (`user` and `admin`)
- auto-generated Swagger docs

## Project Structure

```bash
.
├── app/
│   ├── routers/
│   │   ├── auth.py
│   │   ├── tasks.py
│   │   └── __init__.py
│   ├── auth.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── .env.example
├── Dockerfile
├── README.md
└── requirements.txt
```

## What Each File Does

### `app/main.py`
Starts the FastAPI app, creates the database tables, and registers the routers.

### `app/database.py`
Creates the SQLAlchemy engine, session, and base model.

### `app/models.py`
Contains the database tables:
- `User`
- `Task`

### `app/schemas.py`
Contains the Pydantic models used for request validation and response formatting.

### `app/auth.py`
Handles:
- password hashing
- password verification
- JWT token creation
- current logged-in user lookup

### `app/routers/auth.py`
Authentication endpoints:
- `POST /auth/register`
- `POST /auth/login`

### `app/routers/tasks.py`
Task endpoints:
- `POST /tasks`
- `GET /tasks`
- `GET /tasks/{task_id}`
- `PUT /tasks/{task_id}`
- `DELETE /tasks/{task_id}`

## How the Project Works

1. A user registers.
2. The password is hashed before being stored.
3. The user logs in and gets a JWT access token.
4. That token is sent in the `Authorization: Bearer <token>` header.
5. The user can create, read, update, and delete their own tasks.
6. If a user has role `admin`, they can view all tasks.

## Run Locally

### 1. Create and activate a virtual environment

#### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Start the API
```bash
uvicorn app.main:app --reload
```

### 4. Open Swagger docs
- `http://127.0.0.1:8000/docs`

## Run with Docker

```bash
docker build -t task-api-basic .
docker run -p 8000:8000 task-api-basic
```

## Example Flow

### Register
```json
POST /auth/register
{
  "username": "george",
  "email": "george@example.com",
  "password": "secret123",
  "role": "user"
}
```

### Login
Use form-data in Swagger:
- username: `george`
- password: `secret123`

### Create Task
```json
POST /tasks
{
  "title": "Finish README",
  "description": "Write project explanation",
  "status": "pending"
}
```

## Nice Improvements Later
- PostgreSQL
- Alembic migrations
- tests with pytest
- Redis caching
- rate limiting
- CI with GitHub Actions
