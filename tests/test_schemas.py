
from decimal import Decimal

import pytest
from pydantic import ValidationError

from app.schemas.account import AccountCreate, AccountUpdate
from app.schemas.category import CategoryCreate
from app.schemas.transaction import (
    TransactionCreate,
    TransactionUpdate
)


def test_create_account():
    account = AccountCreate(
        name="Nubank",
        account_type="checking",
        initial_balance="1500.50"
    )

    assert account.name == "Nubank"
    assert account.initial_balance == Decimal("1500.50")


def test_account_name_is_trimmed():
    account = AccountCreate(
        name="  Nubank  ",
        account_type="checking"
    )

    assert account.name == "Nubank"


def test_account_name_cannot_be_empty():
    with pytest.raises(ValidationError):
        AccountCreate(
            name="   ",
            account_type="checking"
        )


def test_update_account():
    account = AccountUpdate(name="Inter")

    data = account.model_dump(exclude_unset=True)

    assert data == {"name": "Inter"}


def test_create_category():
    category = CategoryCreate(
        name="Alimentação",
        category_type="expense"
    )

    assert category.category_type == "expense"


def test_category_name_cannot_be_empty():
    with pytest.raises(ValidationError):
        CategoryCreate(
            name="   ",
            category_type="expense"
        )


def test_transaction_amount_must_be_positive():
    with pytest.raises(ValidationError):
        TransactionCreate(
            description="Compra",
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


def test_transaction_description_cannot_be_empty():
    with pytest.raises(ValidationError):
        TransactionCreate(
            description="   ",
            transaction_type="expense",
            amount="100.00",
            transaction_date="2026-12-28"
        )


def test_transaction_update_partial():
    transaction = TransactionUpdate(
        amount="250.00"
    )

    data = transaction.model_dump(exclude_unset=True)

    assert data == {"amount": Decimal("250.00")}


def test_transaction_update_cannot_set_amount_to_none():
    with pytest.raises(ValidationError):
        TransactionUpdate(amount=None)


def test_transaction_update_can_clear_notes():
    transaction = TransactionUpdate(notes=None)

    data = transaction.model_dump(exclude_unset=True)

    assert data == {"notes": None}


def test_transaction_update_cannot_set_description_to_none():
    with pytest.raises(ValidationError):
        TransactionUpdate(description=None)
