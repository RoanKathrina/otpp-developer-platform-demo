from copy import deepcopy

from app.data.environment_stubs import ENVIRONMENTS


def get_environment(environment: str) -> dict:
    key = environment.lower()
    if key not in ENVIRONMENTS:
        raise KeyError(environment)
    return deepcopy(ENVIRONMENTS[key])
