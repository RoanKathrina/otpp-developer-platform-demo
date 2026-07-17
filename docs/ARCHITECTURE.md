# Architecture

```mermaid
flowchart LR
    U[Roan Kathrina] --> R[React Dashboard]
    R -->|GET /api/dev-platform-dashboard| B[FastAPI BFF]
    B --> E[Environment Service]
    B --> D[Deployment Service]
    E --> ES[(Backend Environment Stubs)]
    D --> DS[(Backend Deployment Stubs)]
    B --> R
```

The dashboard contains no stub business data. React receives one normalized dashboard response from the FastAPI BFF. The BFF aggregates DEV, QA, and UAT service-health data with deployment summaries.
