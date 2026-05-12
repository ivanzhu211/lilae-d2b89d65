# LinguaForge

Local FastAPI prototype for offline language learning workflows.

## Run

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## Test

```bash
pytest
```

## Environment

- `DATABASE_URL`: SQLAlchemy connection string, defaults to a local SQLite file.
- `JWT_SECRET`: signing secret for access tokens.

