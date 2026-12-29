
from uuid import UUID

from app.repositories.category_repository import CategoryRepository
from app.schemas.category import CategoryCreate, CategoryType


class CategoryService:

    def __init__(self):
        self.repository = CategoryRepository()

    def create_category(
        self,
        user_id: UUID,
        data: CategoryCreate
    ) -> dict:
        existing_categories = self.repository.list_by_user(
            user_id,
            data.category_type.value
        )

        normalized_name = data.name.casefold()

        for category in existing_categories:
            if category["name"].casefold() == normalized_name:
                raise ValueError(
                    "Já existe uma categoria com esse nome e tipo."
                )

        payload = data.model_dump(mode="json")

        return self.repository.create(user_id, payload)

    def list_categories(
        self,
        user_id: UUID,
        category_type: CategoryType | None = None
    ) -> list[dict]:
        category_value = (
            category_type.value if category_type else None
        )

        return self.repository.list_by_user(
            user_id,
            category_value
        )

    def get_category(
        self,
        user_id: UUID,
        category_id: UUID
    ) -> dict:
        category = self.repository.get_by_id(
            user_id,
            category_id
        )

        if not category:
            raise ValueError("Categoria não encontrada.")

        return category
