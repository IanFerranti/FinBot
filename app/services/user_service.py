from uuid import UUID

from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate


class UserService:
    def __init__(self):
        self.repository = UserRepository()

    def get_or_create_user(
        self,
        telegram_id: int,
        name: str | None = None,
        timezone: str | None = None
    ) -> dict:
        user_data = {
            "telegram_id": telegram_id,
        }

        if name is not None:
            user_data["name"] = name

        if timezone is not None:
            user_data["timezone"] = timezone

        data = UserCreate(**user_data)

        payload = data.model_dump(
            mode="json",
            exclude_unset=True,
            exclude_none=True
        )

        return self.repository.create_or_update(payload)

    def get_user_by_telegram_id(self, telegram_id: int) -> dict:
        if telegram_id <= 0:
            raise ValueError("Telegram ID inválido.")

        user = self.repository.get_by_telegram_id(telegram_id)

        if not user:
            raise ValueError("Usuário não encontrado.")

        return user

    def get_user_by_id(self, user_id: UUID) -> dict:
        user = self.repository.get_by_id(user_id)

        if not user:
            raise ValueError("Usuário não encontrado.")

        return user