from fastapi import FastAPI
from src.api.routes import tasks # Import your new modular file

app = FastAPI(title="Physical AI Todo API")

# Connect the modular routes
# This makes the routes available at /api/v1/users/{user_id}/tasks
app.include_router(
    tasks.router, 
    prefix="/api/v1", # Adjusted prefix to correctly form /api/v1/users/{user_id}/tasks
    tags=["tasks"]
)

@app.get("/")
def read_root():
    return {"message": "Wel"}