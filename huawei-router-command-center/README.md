# Huawei Router Command Center

Production-oriented starter platform for securely monitoring and managing Huawei routers through a responsive web application.

## Stack
- Frontend: React, TypeScript, Vite, Material UI, TanStack Query, Zustand, Recharts, PWA
- Backend: FastAPI, SQLAlchemy 2, Alembic, PostgreSQL, JWT authentication, Fernet credential encryption
- Infrastructure: Docker Compose, Nginx, health checks

## Included
- User registration/login and JWT access tokens
- Encrypted Huawei router profile credentials
- Router connectivity testing and profile management
- Dashboard snapshot API
- Traffic, signal, device and system information models
- Reboot and Wi-Fi control endpoints
- SMS listing/sending endpoint contracts
- Alerts and historical metric persistence foundation
- Responsive frontend with authentication, dashboard, profiles, controls, SMS, analytics, alerts and settings pages
- Docker deployment and environment templates
- Backend and frontend tests
- Security and deployment documentation

## Important architecture note
The web browser never talks directly to the router. The FastAPI service communicates with the router from the local network, preventing CORS and mixed-content issues and keeping credentials out of browser storage.

## Quick start
1. Copy environment file:
   ```bash
   cp .env.example .env
   ```
2. Set strong values for `SECRET_KEY` and `CREDENTIAL_ENCRYPTION_KEY`.
3. Start services:
   ```bash
   docker compose up --build
   ```
4. Open http://localhost:8080

## Generate an encryption key
```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

## Development
Backend:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

## Router compatibility
Huawei models differ substantially. The adapter in `backend/app/router/huawei.py` centralizes API compatibility. Extend model-specific endpoints there after testing with the target router hardware.

## Security
Read `docs/SECURITY.md` before production use. Never expose a router admin interface directly to the public internet.
