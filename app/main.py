
from fastapi import FastAPI, HTTPException

from app.database import get_supabase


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

    except Exception as error:

        print(f"Erro ao conectar com Supabase: {error}")

        raise HTTPException(
            status_code=503,
            detail="Falha na conexão com o banco de dados."
        )
