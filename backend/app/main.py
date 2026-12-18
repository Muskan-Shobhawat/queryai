
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.query import router as query_router

# Create FastAPI application
app = FastAPI(
    title="Text to SQL AI",
    description="An AI-powered Natural Language to SQL application",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register query routes
app.include_router(
    query_router,
    prefix="/api"
)

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Text to SQL AI!",
        "status": "Backend is running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

