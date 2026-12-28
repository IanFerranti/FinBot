
# FinBot

Assistente financeiro pessoal inteligente integrado ao Telegram.

## Tecnologias

- Python 3.12
- FastAPI
- Docker
- Docker Compose
- Supabase PostgreSQL
- Gemini API

## Executar localmente

```bash
docker compose up --build -d
```

## Verificar logs

```bash
docker compose logs -f finbot-api
```

## Encerrar aplicação

```bash
docker compose down
```

## Endpoints

- GET /
- GET /health
- GET /health/db
- GET /docs
