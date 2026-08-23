from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.analysis import router as analysis_router

app = FastAPI(
    title="CareerCopilot AI API",
    description="AI-powered career intelligence backend",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    analysis_router,
)

@app.get("/")
async def root():
    return {
        "message": "CareerCopilot AI API is running",
        "status": "success",
    }

@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "CareerCopilot AI API",
    }