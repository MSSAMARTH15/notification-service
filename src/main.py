# src/main.py

from fastapi import FastAPI
from .api import notifications
from fastapi.middleware.cors import CORSMiddleware # Import the middleware

app = FastAPI(title="Notification Service API", version="1.0")

# This is the list of websites allowed to connect to your API
origins = [
    "http://localhost:3000",
]

# This section adds the "VIP pass" for your frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# The rest of your app stays the same
app.include_router(
    notifications.router,
    prefix="/api/v1/notifications",
    tags=["Notifications"]
)

@app.get("/health", tags=["Monitoring"])
def health_check():
    """Checks if the service is running."""
    return {"status": "ok", "message": "Notification service is running!"}