# HACKATHON II - Evolution of Todo - Phase II Backend

This directory contains the FastAPI backend for the Phase II Todo application. It provides a complete, secure, and scalable REST API for managing tasks, built with FastAPI, SQLModel, and PostgreSQL.

## Features

-   **FastAPI**: High-performance web framework for building APIs.
-   **SQLModel**: Data models based on Pydantic and SQLAlchemy, providing a single source of truth for data shapes.
-   **PostgreSQL**: A powerful, open-source object-relational database system. Ready for Neon.
-   **Alembic**: Full database migration support.
-   **JWT Authentication**: Secure endpoints using JSON Web Tokens.
-   **Strict User Isolation**: All API endpoints are strictly scoped to the authenticated user, ensuring data privacy.
-   **Environment-based Configuration**: Securely configured via environment variables.

## Project Structure

```
backend/
├── alembic/              # Alembic migration scripts
├── src/                  # Main source code
│   ├── api/
│   │   ├── routes/       # API endpoint definitions
│   │   └── schemas/      # Pydantic/SQLModel schemas
│   ├── models/             # SQLModel table definitions
│   ├── database.py       # Database engine and session setup
│   └── main.py           # FastAPI application entrypoint
├── tests/                # Application tests
├── .env.example          # Example environment variables
├── requirements.txt      # Python dependencies
└── alembic.ini           # Alembic configuration
```

## Setup and Installation

1.  **Create a Virtual Environment**:
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

2.  **Install Dependencies**:
    ```sh
    pip install -r requirements.txt
    ```

3.  **Configure Environment Variables**:
    -   Copy the `.env.example` file to a new file named `.env`:
        ```sh
        cp .env.example .env
        ```
    -   Open the `.env` file and set the following variables:
        -   `DATABASE_URL`: Your PostgreSQL connection string (e.g., from Neon).
        -   `BETTER_AUTH_SECRET`: A long, random, and secret string for JWT signing.

4.  **Run Database Migrations**:
    -   Apply all migrations to set up the database schema:
        ```sh
        alembic upgrade head
        ```

5.  **Run the Application**:
    ```sh
    uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
    ```
    The API will be available at `http://localhost:8000`.

## API Endpoints

All endpoints require a valid JWT `Authorization: Bearer <token>` header. The `{user_id}` in the URL path **must** match the `user_id` encoded in the JWT token.

-   `GET    /api/{user_id}/tasks`: Get all tasks for a user.
-   `POST   /api/{user_id}/tasks`: Create a new task.
-   `GET    /api/{user_id}/tasks/{id}`: Get a single task by its ID.
-   `PUT    /api/{user_id}/tasks/{id}`: Update a task.
-   `DELETE /api/{user_id}/tasks/{id}`: Delete a task.
-   `PATCH  /api/{user_id}/tasks/{id}/complete`: Mark a task as complete.

If a resource is requested that does not belong to the authenticated user, the API will return a `404 Not Found` status.
