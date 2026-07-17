ENVIRONMENTS = {
    "dev": {
        "environment": "DEV",
        "server": "otpp-dev-app-01",
        "status": "HEALTHY",
        "services": {"total": 3, "running": 3, "degraded": 0},
        "service_details": [
            {"name": "market-api", "status": "RUNNING", "version": "v1.3.0"},
            {"name": "pricing-service", "status": "RUNNING", "version": "v1.2.1"},
            {"name": "notification-service", "status": "RUNNING", "version": "v1.1.4"},
        ],
    },
    "qa": {
        "environment": "QA",
        "server": "otpp-qa-app-01",
        "status": "DEGRADED",
        "services": {"total": 3, "running": 2, "degraded": 1},
        "service_details": [
            {"name": "market-api", "status": "RUNNING", "version": "v1.2.0"},
            {"name": "pricing-service", "status": "RUNNING", "version": "v1.1.8"},
            {"name": "notification-service", "status": "DEGRADED", "version": "v1.1.2"},
        ],
    },
    "uat": {
        "environment": "UAT",
        "server": "otpp-uat-app-01",
        "status": "DEGRADED",
        "services": {"total": 3, "running": 2, "degraded": 1},
        "service_details": [
            {"name": "market-api", "status": "RUNNING", "version": "v1.1.9"},
            {"name": "pricing-service", "status": "RUNNING", "version": "v1.1.5"},
            {"name": "notification-service", "status": "DEGRADED", "version": "v1.0.9"},
        ],
    },
}
