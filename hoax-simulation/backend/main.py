from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import settings
from api import simulation

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Breach and Attack Platform API",
    version="1.0.0"
)

# CORS configuration for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(simulation.router, prefix="/api/v1/simulation", tags=["simulation"])

@app.get("/health")
def health_check():
    return {"status": "ok", "project": settings.PROJECT_NAME}
