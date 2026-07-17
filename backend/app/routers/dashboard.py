from fastapi import APIRouter

from app.services.dashboard_service import build_dashboard

router = APIRouter(tags=["Dashboard BFF"])


@router.get("/api/dev-platform-dashboard")
async def dashboard():
    return {
        "status": 200,
        "response_message": "Success",
        "response_body": await build_dashboard(),
    }
