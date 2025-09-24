# PMLDL Assignment 1: Deployment

Minimal deployment of a Hugging Face sentiment model via FastAPI (API) and Streamlit (app), containerized with Docker and orchestrated by docker-compose.

## Run with Docker

```bash
cd code/deployment
# Build images
docker compose build
# Start services
docker compose up -d
# Health check
curl http://localhost:8000/health
# Open app (macOS)
open http://localhost:8501
```

## Project structure

```
code/
  deployment/
    api/           # FastAPI service
    app/           # Streamlit app
  models/          # (optional) training code if you add it later
models/            # (optional) saved models
data/              # (optional) data folder
```

## Notes
- API model: Hugging Face `distilbert-base-uncased-finetuned-sst-2-english` via `transformers` pipeline.
- App uses `API_URL` env var (set to `http://api:8000` in docker-compose).
- Stop services: `docker compose down` from `code/deployment`.
