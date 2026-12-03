# url-shortener-devops

A small URL shortener (FastAPI + Postgres + Redis) used as a hands-on DevOps learning project.

## Run locally

Requirements: Docker with the Compose plugin.

```bash
cp .env.example .env        # then edit the values in .env
docker compose up --build
```

The API is then on http://localhost:8000:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/shorten -H 'Content-Type: application/json' -d '{"url": "https://example.com"}'
curl -i http://localhost:8000/<code>
```

Stop with `docker compose down` (add `-v` to also delete the Postgres volume).
