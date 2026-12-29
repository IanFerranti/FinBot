
from uuid import UUID

from app.database import get_supabase


class TransactionRepository:

    def __init__(self):
        self.db = get_supabase()

    def create(self, user_id: UUID, data: dict) -> dict:
        payload = {
            **data,
            "user_id": str(user_id)
        }

        response = (
            self.db.table("transactions")
            .insert(payload)
            .execute()
        )

        if not response.data:
            raise RuntimeError("Não foi possível criar a transação.")

        return response.data[0]

    def list_by_user(
        self,
        user_id: UUID,
        transaction_type: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
        limit: int = 100
    ) -> list[dict]:

        if not 1 <= limit <= 500:
            raise ValueError("O limite deve estar entre 1 e 500.")

        query = (
            self.db.table("transactions")
            .select("*")
            .eq("user_id", str(user_id))
        )

        if transaction_type:
            query = query.eq("transaction_type", transaction_type)

        if start_date:
            query = query.gte("transaction_date", start_date)

        if end_date:
            query = query.lte("transaction_date", end_date)

        response = (
            query
            .order("transaction_date", desc=True)
            .limit(limit)
            .execute()
        )

        return response.data or []

    def get_by_id(
        self,
        user_id: UUID,
        transaction_id: UUID
    ) -> dict | None:

        response = (
            self.db.table("transactions")
            .select("*")
            .eq("id", str(transaction_id))
            .eq("user_id", str(user_id))
            .limit(1)
            .execute()
        )

        return response.data[0] if response.data else None

    def update(
        self,
        user_id: UUID,
        transaction_id: UUID,
        data: dict
    ) -> dict | None:

        allowed_fields = {
            "account_id",
            "category_id",
            "description",
            "amount",
            "transaction_date",
            "payment_method",
            "notes"
        }

        payload = {
            key: value
            for key, value in data.items()
            if key in allowed_fields
        }

        if not payload:
            return None

        response = (
            self.db.table("transactions")
            .update(payload)
            .eq("id", str(transaction_id))
            .eq("user_id", str(user_id))
            .execute()
        )

        return response.data[0] if response.data else None

    def delete(
        self,
        user_id: UUID,
        transaction_id: UUID
    ) -> bool:

        response = (
            self.db.table("transactions")
            .delete()
            .eq("id", str(transaction_id))
            .eq("user_id", str(user_id))
            .execute()
        )

        return bool(response.data)
