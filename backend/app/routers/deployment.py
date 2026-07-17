from fastapi import APIRouter, HTTPException

from app.services.deployment_service import get_deployment_summary

router = APIRouter(prefix="/api/deployment", tags=["Deployment stubs"])


@router.get("/details/{environment}")
async def deployment_details(environment: str):
    try:
        data = get_deployment_summary(environment)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Environment not found") from exc

    return {"status": 200, "response_message": "Success", "response_body": data}
