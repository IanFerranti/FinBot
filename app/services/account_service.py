
from uuid import UUID

from app.repositories.account_repository import AccountRepository
from app.schemas.account import AccountCreate, AccountUpdate


class AccountService:

    def __init__(self):
        self.repository = AccountRepository()

    def create_account(
        self,
        user_id: UUID,
        data: AccountCreate
    ) -> dict:
        payload = data.model_dump(mode="json")

        return self.repository.create(user_id, payload)

    def list_accounts(self, user_id: UUID) -> list[dict]:
        return self.repository.list_by_user(user_id)

    def get_account(
        self,
        user_id: UUID,
        account_id: UUID
    ) -> dict:
        account = self.repository.get_by_id(user_id, account_id)

        if not account:
            raise ValueError("Conta não encontrada.")

        return account

    def update_account(
        self,
        user_id: UUID,
        account_id: UUID,
        data: AccountUpdate
    ) -> dict:
        self.get_account(user_id, account_id)

        payload = data.model_dump(
            mode="json",
            exclude_unset=True,
            exclude_none=True
        )

        if not payload:
            raise ValueError(
                "Nenhum dado foi informado para atualização."
            )

        updated = self.repository.update(
            user_id,
            account_id,
            payload
        )

        if not updated:
            raise ValueError("Não foi possível atualizar a conta.")

        return updated

    def deactivate_account(
        self,
        user_id: UUID,
        account_id: UUID
    ) -> dict:
        self.get_account(user_id, account_id)

        updated = self.repository.update(
            user_id,
            account_id,
            {"active": False}
        )

        if not updated:
            raise ValueError("Não foi possível desativar a conta.")

        return updated
