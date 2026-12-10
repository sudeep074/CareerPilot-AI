
from fastapi import FastAPI

from database import Base, engine
from models import User
from routes.auth import router as auth_router
from routes.profile import router as profile_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CareerPilot AI",
    description="AI-Powered Job Search and Resume Intelligence Platform",
    version="1.0.0"
)

# Register authentication routes
app.include_router(auth_router)

# Register profile routes
app.include_router(profile_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to CareerPilot AI!",
        "status": "Backend is running successfully"
    }
