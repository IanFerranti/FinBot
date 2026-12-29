
from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class TransactionType(str, Enum):
    INCOME = "income"
    EXPENSE = "expense"
    TRANSFER = "transfer"
    CARD_PAYMENT = "card_payment"


class PaymentMethod(str, Enum):
    CASH = "cash"
    DEBIT = "debit"
    CREDIT = "credit"
    PIX = "pix"
    OTHER = "other"


class TransactionCreate(BaseModel):
    account_id: UUID | None = None
    category_id: UUID | None = None
    card_id: UUID | None = None
    invoice_id: UUID | None = None

    transaction_type: TransactionType

    payment_method: PaymentMethod = PaymentMethod.CASH

    description: str = Field(
        min_length=1,
        max_length=255
    )

    amount: Decimal = Field(
        gt=0,
        max_digits=14,
        decimal_places=2
    )

    transaction_date: date

    notes: str | None = Field(
        default=None,
        max_length=1000
    )

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )


class TransactionUpdate(BaseModel):
    account_id: UUID = None
    category_id: UUID = None

    description: str = Field(
        default=None,
        min_length=1,
        max_length=255
    )

    amount: Decimal = Field(
        default=None,
        gt=0,
        max_digits=14,
        decimal_places=2
    )

    transaction_date: date = None

    payment_method: PaymentMethod = None

    notes: str | None = Field(
        default=None,
        max_length=1000
    )

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )


class TransactionResponse(BaseModel):
    id: UUID
    user_id: UUID

    account_id: UUID | None
    category_id: UUID | None
    card_id: UUID | None
    invoice_id: UUID | None

    transaction_type: TransactionType
    payment_method: PaymentMethod

    description: str
    amount: Decimal
    transaction_date: date
    notes: str | None

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
