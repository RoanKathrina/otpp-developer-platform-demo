from copy import deepcopy

from app.data.deployment_stubs import DEPLOYMENT_SUMMARIES


def get_deployment_summary(environment: str) -> dict:
    key = environment.lower()
    if key not in DEPLOYMENT_SUMMARIES:
        raise KeyError(environment)
    return deepcopy(DEPLOYMENT_SUMMARIES[key])
