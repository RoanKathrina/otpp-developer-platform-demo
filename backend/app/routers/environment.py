from fastapi import APIRouter, HTTPException

from app.services.environment_service import get_environment

router = APIRouter(prefix="/api/environment", tags=["Environment stubs"])


@router.get("/details/{environment}")
async def environment_details(environment: str):
    try:
        data = get_environment(environment)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Environment not found") from exc

    return {"status": 200, "response_message": "Success", "response_body": data}
