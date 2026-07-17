import asyncio
from copy import deepcopy

from app.data.deployment_stubs import ACTIVITY_FEED, RECENT_DEPLOYMENTS
from app.services.deployment_service import get_deployment_summary
from app.services.environment_service import get_environment


async def _load_environment(environment: str) -> dict:
    # These synchronous stub calls are wrapped with to_thread so the aggregation
    # pattern can later be replaced by real async HTTP clients without changing
    # the dashboard contract.
    environment_data, deployment_data = await asyncio.gather(
        asyncio.to_thread(get_environment, environment),
        asyncio.to_thread(get_deployment_summary, environment),
    )
    environment_data["deployments"] = deployment_data
    return environment_data


async def build_dashboard() -> dict:
    environments = await asyncio.gather(
        _load_environment("dev"),
        _load_environment("qa"),
        _load_environment("uat"),
    )

    return {
        "environments": environments,
        "recent_deployments": deepcopy(RECENT_DEPLOYMENTS),
        "activity_feed": deepcopy(ACTIVITY_FEED),
    }
