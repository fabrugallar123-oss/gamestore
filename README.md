# GameStore

Full-stack video game store monorepo built with **FastAPI + SQLModel + Alembic** (backend) and **React 19 + Vite + Tailwind CSS v4** (frontend).

## Project Structure

```text
GameStore-main/
├── backend/
│   ├── alembic/                # Database migrations (SQLite local / PostgreSQL prod)
│   ├── src/
│   │   ├── core/               # Configuration (env vars) and DB engine/session
│   │   ├── models/             # SQLModel tables and Pydantic schemas
│   │   ├── services/           # Business logic, validations, and persistence
│   │   ├── routers/            # Thin HTTP controllers
│   │   └── main.py             # FastAPI app, CORS, pagination, /health
│   ├── .env.example
│   ├── alembic.ini
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── config/             # Environment config (API_URL)
│   │   ├── services/           # Centralized API client and resource services
│   │   ├── hooks/              # Reusable hooks (useDebounce)
│   │   ├── context/            # CartContext & UserContext
│   │   ├── components/         # Reusable UI components
│   │   └── pages/              # Route views (including 404 NotFound)
│   ├── .env.example
│   ├── package.json
│   └── vercel.json             # SPA rewrite rules for Vercel
├── render.yaml                 # Render Blueprint for backend deployment
└── README.md
```

## Local Development

### 1. Backend

```bash
cd backend
python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# macOS / Linux:
# source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
alembic upgrade head
uvicorn src.main:app --reload
```

- API: `http://127.0.0.1:8000`
- Swagger docs: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

### 2. Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

- App: `http://localhost:5173`

## Production Deployment (Neon + Render + Vercel)

1. **PostgreSQL Database (Neon)**
   - Create a free project in [Neon](https://neon.tech) and copy the PostgreSQL connection string (`postgresql://...`).

2. **Backend (Render)**
   - Push this repository to GitHub.
   - In [Render](https://render.com), create a new **Blueprint** (auto-detects `render.yaml`) or a **Web Service** with `Root Directory = backend`.
   - Set environment variables:
     - `DATABASE_URL`: your Neon PostgreSQL connection string
     - `CORS_ORIGINS`: your Vercel production URL (e.g. `https://your-app.vercel.app`)
   - Render automatically runs `alembic upgrade head` before starting Uvicorn and monitors `/health`.

3. **Frontend (Vercel)**
   - In [Vercel](https://vercel.com), import the same GitHub repository.
   - Set **Root Directory** to `frontend`.
   - Set environment variable:
     - `VITE_API_URL`: your Render backend URL (e.g. `https://gamestore-api.onrender.com`, without trailing slash)
   - Deploy. If the Vercel URL changes, update `CORS_ORIGINS` in Render to match.
