from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.dashboard import router as dashboard_router
from app.routers.deployment import router as deployment_router
from app.routers.environment import router as environment_router

app = FastAPI(
    title="OTPP Developer Platform API",
    version="1.0.0",
    description="Independent portfolio demo with backend-only stub data.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard_router)
app.include_router(environment_router)
app.include_router(deployment_router)


@app.get("/")
async def root():
    return {
        "service": "OTPP Developer Platform API",
        "status": "running",
        "docs": "/docs",
        "dashboard": "/api/dev-platform-dashboard",
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
