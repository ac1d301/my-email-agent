"""FastAPI main application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import init_db, get_db
from app.api import inbox_routes, prompt_routes, agent_routes, drafts_routes
from app.services.prompt_service import PromptService
import os

# Create FastAPI app
app = FastAPI(
    title="Email Productivity Agent API",
    description="Intelligent email management with LLM-powered categorization, task extraction, and conversational agent",
    version="1.0.0"
)

# Get frontend URL from environment (for CORS)
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

# Configure CORS based on environment
allowed_origins = [
    "http://localhost:5173",  # Local Vite dev server
    "http://localhost:3000",  # Alternative local port
]

# Add production frontend URL if in production
if ENVIRONMENT == "production" and FRONTEND_URL:
    allowed_origins.append(FRONTEND_URL)
    # Also allow Vercel preview deployments
    allowed_origins.append("https://*.vercel.app")

# In development, allow all origins for easier testing
if ENVIRONMENT == "development":
    allowed_origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(inbox_routes.router)
app.include_router(prompt_routes.router)
app.include_router(agent_routes.router)
app.include_router(drafts_routes.router)


@app.on_event("startup")
async def startup_event():
    """Initialize database and default prompts on startup."""
    print("🚀 Starting Email Productivity Agent API...")
    
    # Initialize database
    init_db()
    
    # Initialize default prompts
    db = next(get_db())
    try:
        PromptService.initialize_default_prompts(db)
    finally:
        db.close()
    
    print("✅ API ready!")


@app.get("/")
def root():
    """Root endpoint with API info."""
    return {
        "message": "Email Productivity Agent API",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running"
    }


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
