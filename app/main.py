
import logging

from fastapi import FastAPI, HTTPException

from app.database import get_supabase


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


app = FastAPI(
    title="FinBot API",
    description="Assistente financeiro pessoal inteligente.",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "application": "FinBot",
        "version": "0.1.0",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "application": "FinBot",
        "status": "healthy"
    }


@app.get("/health/db")
def database_health():
    try:
        supabase = get_supabase()

        supabase.table("users") \
            .select("id") \
            .limit(1) \
            .execute()

        return {
            "status": "connected",
            "database": "Supabase",
            "message": "Conexão realizada com sucesso."
        }

    except Exception:
        logger.exception("Erro ao conectar com Supabase.")

        raise HTTPException(
            status_code=503,
            detail="Falha na conexão com o banco de dados."
        )
