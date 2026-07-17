DEPLOYMENT_SUMMARIES = {
    "dev": {"total": 3, "successful": 3, "failed": 0},
    "qa": {"total": 5, "successful": 3, "failed": 2},
    "uat": {"total": 5, "successful": 3, "failed": 2},
}

RECENT_DEPLOYMENTS = [
    {
        "id": "DEP-20260716-001",
        "service": "market-api",
        "environment": "DEV",
        "version": "v1.3.0",
        "status": "SUCCESS",
        "deployed_by": "Roan Kathrina",
        "deployed_at": "Today, 10:15 AM",
    },
    {
        "id": "DEP-20260716-002",
        "service": "pricing-service",
        "environment": "QA",
        "version": "v1.1.8",
        "status": "SUCCESS",
        "deployed_by": "Roan Kathrina",
        "deployed_at": "Today, 9:42 AM",
    },
    {
        "id": "DEP-20260715-003",
        "service": "notification-service",
        "environment": "QA",
        "version": "v1.1.2",
        "status": "FAILED",
        "deployed_by": "Roan Kathrina",
        "deployed_at": "Yesterday, 4:20 PM",
    },
    {
        "id": "DEP-20260715-004",
        "service": "market-api",
        "environment": "UAT",
        "version": "v1.1.9",
        "status": "SUCCESS",
        "deployed_by": "Roan Kathrina",
        "deployed_at": "Yesterday, 1:05 PM",
    },
]

ACTIVITY_FEED = [
    {
        "id": "ACT-001",
        "type": "deployment",
        "message": "market-api v1.3.0 deployed to DEV",
        "actor": "Roan Kathrina",
        "timestamp": "10 minutes ago",
    },
    {
        "id": "ACT-002",
        "type": "health",
        "message": "QA notification-service reported degraded health",
        "actor": "Platform health check",
        "timestamp": "28 minutes ago",
    },
    {
        "id": "ACT-003",
        "type": "deployment",
        "message": "pricing-service v1.1.8 deployed to QA",
        "actor": "Roan Kathrina",
        "timestamp": "43 minutes ago",
    },
    {
        "id": "ACT-004",
        "type": "health",
        "message": "UAT notification-service entered idle state",
        "actor": "Platform health check",
        "timestamp": "1 hour ago",
    },
]
