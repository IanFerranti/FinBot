
from datetime import datetime
from decimal import Decimal
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class AccountType(str, Enum):
    CHECKING = "checking"
    SAVINGS = "savings"
    CASH = "cash"
    INVESTMENT = "investment"


class AccountCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=100
    )

    account_type: AccountType

    initial_balance: Decimal = Field(
        default=Decimal("0.00"),
        max_digits=14,
        decimal_places=2
    )

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )


class AccountUpdate(BaseModel):
    name: str = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    account_type: AccountType = None

    active: bool = None

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )


class AccountResponse(BaseModel):
    id: UUID
    user_id: UUID
    name: str
    account_type: AccountType
    initial_balance: Decimal
    active: bool
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
