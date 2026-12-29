
from uuid import UUID

from app.repositories.transaction_repository import TransactionRepository
from app.repositories.account_repository import AccountRepository
from app.repositories.category_repository import CategoryRepository

from app.schemas.transaction import (
    TransactionCreate,
    TransactionUpdate,
    TransactionType
)


class TransactionService:

    def __init__(self):
        self.repository = TransactionRepository()
        self.account_repository = AccountRepository()
        self.category_repository = CategoryRepository()

    def _validate_account(
        self,
        user_id: UUID,
        account_id: UUID
    ) -> dict:

        account = self.account_repository.get_by_id(
            user_id,
            account_id
        )

        if not account:
            raise ValueError(
                "Conta não encontrada ou não pertence ao usuário."
            )

        if not account.get("active", True):
            raise ValueError("A conta informada está inativa.")

        return account

    def _validate_category(
        self,
        user_id: UUID,
        category_id: UUID,
        transaction_type: str
    ) -> dict:

        category = self.category_repository.get_by_id(
            user_id,
            category_id
        )

        if not category:
            raise ValueError(
                "Categoria não encontrada ou não pertence ao usuário."
            )

        if category["category_type"] != transaction_type:
            raise ValueError(
                "O tipo da categoria não corresponde ao tipo da transação."
            )

        return category

    def create(
        self,
        user_id: UUID,
        data: TransactionCreate
    ) -> dict:

        if data.transaction_type not in (
            TransactionType.INCOME,
            TransactionType.EXPENSE
        ):
            raise ValueError(
                "Este módulo aceita somente receitas e despesas."
            )

        if not data.account_id:
            raise ValueError("É necessário informar uma conta.")

        if not data.category_id:
            raise ValueError("É necessário informar uma categoria.")

        if data.payment_method == "credit":
            raise ValueError(
                "Compras no crédito serão implementadas no módulo de cartões."
            )

        self._validate_account(
            user_id,
            data.account_id
        )

        self._validate_category(
            user_id,
            data.category_id,
            data.transaction_type.value
        )

        payload = data.model_dump(
            mode="json",
            exclude_none=True
        )

        return self.repository.create(user_id, payload)

    def list(
        self,
        user_id: UUID,
        transaction_type: str | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
        limit: int = 100
    ) -> list[dict]:

        if not 1 <= limit <= 500:
            raise ValueError("O limite deve estar entre 1 e 500.")

        if transaction_type and transaction_type not in (
            "income",
            "expense"
        ):
            raise ValueError("Tipo de transação inválido.")

        if start_date and end_date and start_date > end_date:
            raise ValueError(
                "A data inicial não pode ser posterior à final."
            )

        return self.repository.list_by_user(
            user_id=user_id,
            transaction_type=transaction_type,
            start_date=start_date,
            end_date=end_date,
            limit=limit
        )

    def get(
        self,
        user_id: UUID,
        transaction_id: UUID
    ) -> dict:

        transaction = self.repository.get_by_id(
            user_id,
            transaction_id
        )

        if not transaction:
            raise ValueError("Transação não encontrada.")

        return transaction

    def update(
        self,
        user_id: UUID,
        transaction_id: UUID,
        data: TransactionUpdate
    ) -> dict:

        current = self.get(user_id, transaction_id)

        if current["transaction_type"] not in ("income", "expense"):
            raise ValueError(
                "Este módulo só permite atualizar receitas e despesas."
            )

        payload = data.model_dump(
            mode="json",
            exclude_unset=True
        )

        if not payload:
            raise ValueError(
                "Informe pelo menos um campo para atualizar."
            )

        if payload.get("payment_method") == "credit":
            raise ValueError(
                "Compras no crédito serão implementadas no módulo de cartões."
            )

        if "account_id" in payload:
            if payload["account_id"] is None:
                raise ValueError("A conta não pode ser removida.")

            self._validate_account(
                user_id,
                payload["account_id"]
            )

        if "category_id" in payload:
            if payload["category_id"] is None:
                raise ValueError("A categoria não pode ser removida.")

            self._validate_category(
                user_id,
                payload["category_id"],
                current["transaction_type"]
            )

        updated = self.repository.update(
            user_id,
            transaction_id,
            payload
        )

        if not updated:
            raise ValueError("Não foi possível atualizar a transação.")

        return updated

    def delete(
        self,
        user_id: UUID,
        transaction_id: UUID
    ) -> bool:

        self.get(user_id, transaction_id)

        deleted = self.repository.delete(
            user_id,
            transaction_id
        )

        if not deleted:
            raise ValueError("Não foi possível excluir a transação.")

        return deleted
