from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.routes import api_router
from src.db.database import engine # Use src.db.database
from sqlmodel import SQLModel

app = FastAPI(
    title="HACKATHON II - Evolution of Todo - Phase II Backend",
    description="A secure and scalable REST API for managing tasks with authentication.",
    version="1.0.0",
)

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect the modular routes
app.include_router(
    api_router, # Include the main api_router
    prefix="/api/v1",
    tags=["tasks", "authentication"]
)

@app.get("/", tags=["Health Check"])
def read_root():
    """A simple health check endpoint."""
    return {"message": "Welcome to the Physical AI Todo API with Authentication!"}
