# Nordstrom AI Concierge

An AI-powered personal shopping concierge for Nordstrom, built in progressive phases from a traditional full-stack app to a production multi-agent system.

## Phase Roadmap

| Phase | Focus | Status |
|-------|-------|--------|
| 1 | Traditional Full-Stack (FastAPI + React) | ✅ Current |
| 2 | RAG — Product semantic search | 🔜 |
| 3 | Agent — LangGraph shopping agent | 🔜 |
| 4 | Tool-using Agent | 🔜 |
| 5 | Context Engineering | 🔜 |
| 6 | Memory | 🔜 |
| 7 | Guardrails | 🔜 |
| 8 | Evaluation | 🔜 |
| 9 | Observability | 🔜 |
| 10 | Multi-Agent | 🔜 |
| 11 | Production Architecture | 🔜 |

## Tech Stack

**Backend**: Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2.0 (async), Alembic, PostgreSQL, `uv`
**Frontend**: Vite, React 18, TypeScript, TailwindCSS v3, Redux Toolkit (RTK Query), React Router v6

## Local Development

### Prerequisites
- Docker & Docker Compose
- [uv](https://docs.astral.sh/uv/) (Python package manager)
- Node.js 20+

### 1. Clone & configure environment

```bash
cp backend/.env.example backend/.env
# Edit backend/.env with your values
```

### 2. Start with Docker Compose

```bash
docker compose up --build
```

Services:
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs (Swagger)**: http://localhost:8000/docs
- **PostgreSQL**: localhost:5432

### 3. Run migrations & seed data

```bash
# In a new terminal (or after compose is up)
docker compose exec backend uv run alembic upgrade head
docker compose exec backend uv run python data/seed.py
```

### 4. Run without Docker (backend)

```bash
cd backend
uv sync
uv run alembic upgrade head
uv run uvicorn main:app --reload
```

### 5. Run without Docker (frontend)

```bash
cd frontend
npm install
npm run dev
```

## Project Structure

```
nordstrom-ai-concierge/
├── frontend/          # Vite + React + TypeScript
├── backend/           # FastAPI + SQLAlchemy
│   ├── api/           # Route handlers
│   ├── models/        # SQLAlchemy ORM models
│   ├── services/      # Business logic
│   ├── db/            # DB session + Alembic migrations
│   ├── agents/        # (Phase 3+) LangGraph agents
│   ├── retrieval/     # (Phase 2+) RAG retrieval
│   ├── memory/        # (Phase 6+) Agent memory
│   ├── guardrails/    # (Phase 7+) Safety guardrails
│   └── evaluations/   # (Phase 8+) Evals
├── data/              # Seed data & evaluation datasets
├── infrastructure/    # Docker + Terraform
└── tests/             # Backend & frontend tests
```

## Demo Credentials

After seeding, three demo accounts are available:

| Email | Password | Description |
|-------|----------|-------------|
| alex.smith@example.com | demo1234 | Women's fashion shopper |
| jordan.lee@example.com | demo1234 | Men's casual/athletic |
| sam.chen@example.com | demo1234 | Unisex luxury buyer |
