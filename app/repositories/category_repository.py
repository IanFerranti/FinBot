
from uuid import UUID

from app.database import get_supabase


class CategoryRepository:

    def __init__(self):
        self.db = get_supabase()

    def create(self, user_id: UUID, data: dict) -> dict:
        payload = {
            **data,
            "user_id": str(user_id)
        }

        response = (
            self.db.table("categories")
            .insert(payload)
            .execute()
        )

        if not response.data:
            raise RuntimeError("Não foi possível criar a categoria.")

        return response.data[0]

    def list_by_user(
        self,
        user_id: UUID,
        category_type: str | None = None
    ) -> list[dict]:
        query = (
            self.db.table("categories")
            .select("*")
            .eq("user_id", str(user_id))
        )

        if category_type:
            query = query.eq("category_type", category_type)

        response = query.order("name").execute()

        return response.data or []

    def get_by_id(
        self,
        user_id: UUID,
        category_id: UUID
    ) -> dict | None:
        response = (
            self.db.table("categories")
            .select("*")
            .eq("id", str(category_id))
            .eq("user_id", str(user_id))
            .limit(1)
            .execute()
        )

        return response.data[0] if response.data else None
