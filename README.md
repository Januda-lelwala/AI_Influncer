# AI Influencer Agent Backend

Production-oriented backend scaffold for creating AI influencer agents, generating post drafts, approving or scheduling them, and publishing approved content to Instagram through the Instagram Graph API.

## Stack

- API: FastAPI
- Database: PostgreSQL
- Queue: Redis + Celery
- Agent orchestration: LangGraph-style workflows
- Storage: S3-compatible object storage such as AWS S3, Cloudflare R2, or Supabase Storage
- Integrations: Meta Instagram Graph API
- Optional publishing adapter: Buffer GraphQL API for posting to connected Instagram channels

## Layout

See [docs/architecture.md](docs/architecture.md) for the full backend architecture, database schema, REST endpoints, worker jobs, and publishing flow.

See [docs/buffer-instagram-walkthrough.md](docs/buffer-instagram-walkthrough.md) for the Buffer-based workflow to draft, queue, schedule, or post to Instagram through Buffer's API.

## Local Services

```bash
cp .env.example .env
docker compose up -d postgres redis
```

## Development

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Run a worker:

```bash
cd backend
celery -A app.workers.celery_app.celery_app worker --loglevel=info
```
