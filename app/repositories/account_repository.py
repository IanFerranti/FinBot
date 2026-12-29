
from uuid import UUID

from app.database import get_supabase


class AccountRepository:

    def __init__(self):
        self.db = get_supabase()

    def create(self, user_id: UUID, data: dict) -> dict:
        payload = {
            **data,
            "user_id": str(user_id)
        }

        response = (
            self.db.table("accounts")
            .insert(payload)
            .execute()
        )

        return response.data[0]

    def list_by_user(self, user_id: UUID) -> list[dict]:
        response = (
            self.db.table("accounts")
            .select("*")
            .eq("user_id", str(user_id))
            .order("created_at", desc=True)
            .execute()
        )

        return response.data

    def get_by_id(
        self,
        user_id: UUID,
        account_id: UUID
    ) -> dict | None:
        response = (
            self.db.table("accounts")
            .select("*")
            .eq("id", str(account_id))
            .eq("user_id", str(user_id))
            .limit(1)
            .execute()
        )

        return response.data[0] if response.data else None

    def update(
        self,
        user_id: UUID,
        account_id: UUID,
        data: dict
    ) -> dict | None:
        response = (
            self.db.table("accounts")
            .update(data)
            .eq("id", str(account_id))
            .eq("user_id", str(user_id))
            .execute()
        )

        return response.data[0] if response.data else None
