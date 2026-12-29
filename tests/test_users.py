
from app.services.user_service import UserService


service = UserService()

# Utilize um Telegram ID de teste válido.
TEST_TELEGRAM_ID = 123456789


def test_create_or_update_user():
    user = service.get_or_create_user(
        telegram_id=TEST_TELEGRAM_ID,
        name="Usuario Teste FinBot"
    )

    assert user["telegram_id"] == TEST_TELEGRAM_ID
    assert user["name"] == "Usuario Teste FinBot"
    assert user["id"] is not None

    print("\nUsuário cadastrado:")
    print(user)


def test_get_user_by_telegram_id():
    user = service.get_user_by_telegram_id(
        TEST_TELEGRAM_ID
    )

    assert user["telegram_id"] == TEST_TELEGRAM_ID

    print("\nUsuário encontrado:")
    print(user)


def test_get_or_create_does_not_duplicate_user():
    first_user = service.get_or_create_user(
        telegram_id=TEST_TELEGRAM_ID,
        name="Usuario Teste FinBot"
    )

    second_user = service.get_or_create_user(
        telegram_id=TEST_TELEGRAM_ID,
        name="Usuario Teste FinBot"
    )

    assert first_user["id"] == second_user["id"]


def test_get_user_by_id():
    user = service.get_user_by_telegram_id(
        TEST_TELEGRAM_ID
    )

    found_user = service.get_user_by_id(user["id"])

    assert found_user["id"] == user["id"]
