
from uuid import UUID

from app.database import get_supabase


class UserRepository:

    def __init__(self):
        self.db = get_supabase()

    def get_by_telegram_id(
        self,
        telegram_id: int
    ) -> dict | None:

        response = (
            self.db.table("users")
            .select("*")
            .eq("telegram_id", telegram_id)
            .limit(1)
            .execute()
        )

        return response.data[0] if response.data else None

    def get_by_id(
        self,
        user_id: UUID
    ) -> dict | None:

        response = (
            self.db.table("users")
            .select("*")
            .eq("id", str(user_id))
            .limit(1)
            .execute()
        )

        return response.data[0] if response.data else None

    def create_or_update(
        self,
        data: dict
    ) -> dict:

        response = (
            self.db.table("users")
            .upsert(
                data,
                on_conflict="telegram_id"
            )
            .execute()
        )

        if not response.data:
            raise RuntimeError(
                "Não foi possível cadastrar ou atualizar o usuário."
            )

        return response.data[0]
