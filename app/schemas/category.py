
from datetime import datetime
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class CategoryType(str, Enum):
    INCOME = "income"
    EXPENSE = "expense"


class CategoryCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=100
    )

    category_type: CategoryType

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )


class CategoryResponse(BaseModel):
    id: UUID
    user_id: UUID
    name: str
    category_type: CategoryType
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )
