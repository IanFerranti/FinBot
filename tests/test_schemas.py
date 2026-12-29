
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.account import AccountCreate
from app.schemas.category import CategoryCreate
from app.schemas.transaction import TransactionCreate


def test_create_account():
    account = AccountCreate(
        name="Nubank",
        account_type="checking",
        initial_balance="1500.50"
    )

    assert account.name == "Nubank"
    assert account.initial_balance == Decimal("1500.50")


def test_create_category():
    category = CategoryCreate(
        name="Alimentação",
        category_type="expense"
    )

    assert category.category_type == "expense"


def test_transaction_amount_must_be_positive():
    with pytest.raises(ValidationError):
        TransactionCreate(
            description="Compra no mercado",
            transaction_type="expense",
            amount="-100.00",
            transaction_date="2026-12-28"
        )


def test_transaction_amount_uses_decimal():
    transaction = TransactionCreate(
        description="Salário",
        transaction_type="income",
        amount="3500.50",
        transaction_date="2026-12-28"
    )

    assert transaction.amount == Decimal("3500.50")
