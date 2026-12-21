# Employee Analytics Full-Stack Demo

This ZIP contains:
- `backend/`: FastAPI + SQLite + Bearer-token protected employee and analytics APIs.
- `frontend/`: React + Vite dashboard that calls the backend through a local Vite proxy.

## 1. Start the backend (Terminal 1)
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export API_BEARER_TOKEN="my-demo-token"
python -m uvicorn app.main:app --reload --port 8000
```
Backend: http://127.0.0.1:8000 and Swagger: http://127.0.0.1:8000/docs

## 2. Start the frontend (Terminal 2)
```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```
Open the URL Vite prints, normally http://localhost:5173.

The frontend `.env` has `VITE_API_TOKEN=my-demo-token`. It must match the backend `API_BEARER_TOKEN`. Restart Vite after changing `.env`.

## Important security note
This is an assessment/demo app using fictional employee data. The frontend token is bundled into browser code and is NOT secure for production. Do not use real employee information or production credentials. For production, use a proper user login and server-side token handling.

## CherryBot
CherryBot can call the FastAPI endpoints separately. If CherryBot is cloud-hosted, it cannot call your Mac's localhost directly; use an approved secure tunnel or an accessible deployment. The local React UI does not make the backend automatically reachable from cloud.
