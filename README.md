# OTPP Developer Platform — Portfolio Demo

An independently created portfolio project demonstrating a React dashboard, a FastAPI BFF, modular backend services, and backend-only stub responses for DEV, QA, and UAT.

> This is not an official Ontario Teachers' Pension Plan product. The name and red visual direction are used only to align the portfolio discussion with the target role. The included mark is a text-based portfolio mark, not an official corporate logo.

## Current scope

- Dashboard: implemented end to end
- Environments: placeholder
- Deployments: placeholder
- Audit Logs: placeholder
- Logged-in and deploying user: **Roan Kathrina**

## Stub scenario

| Environment | Server | Deployments | Successful | Services | Running | Degraded/Idle |
|---|---|---:|---:|---:|---:|---:|
| DEV | otpp-dev-app-01 | 3 | 3 | 3 | 3 | 0 |
| QA | otpp-qa-app-01 | 5 | 3 | 3 | 2 | 1 |
| UAT | otpp-uat-app-01 | 5 | 3 | 3 | 2 | 1 |

## Run in GitHub Codespaces

### Terminal 1 — backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

FastAPI:

- API root: `http://localhost:8000/`
- Swagger: `http://localhost:8000/docs`
- Dashboard: `http://localhost:8000/api/dev-platform-dashboard`

### Terminal 2 — frontend

From the repository root:

```bash
npm install
npm run dev
```

Open the forwarded port `5173`.

## Why `npm run dev` now works from the root

The root `package.json` uses an npm workspace for `frontend`. Running `npm install` at the repository root installs Vite and React for that workspace. The root `dev` script delegates to the frontend workspace.

## Backend endpoints

```text
GET /api/dev-platform-dashboard
GET /api/environment/details/dev
GET /api/environment/details/qa
GET /api/environment/details/uat
GET /api/deployment/details/dev
GET /api/deployment/details/qa
GET /api/deployment/details/uat
GET /health
```

## Project structure

```text
otpp-developer-platform/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── styles/
│   ├── package.json
│   └── vite.config.js
├── backend/
│   ├── app/
│   │   ├── data/
│   │   ├── routers/
│   │   ├── services/
│   │   └── main.py
│   ├── requirements.txt
│   └── run.py
├── docs/
├── .devcontainer/
└── package.json
```
