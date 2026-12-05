import pytest
import random
import string
from lib_db import create_customer, get_customer_by_email, update_customer, delete_customer


# Вспомогательная функция для генерации случайных строк (чтобы email не повторялись)
def random_string(length=5):
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def test_create_customer(connection):
    """1. Тест на создание нового клиента."""
    email = f"{random_string()}@test.com"
    data = {"firstname": "Ivan", "lastname": "Ivanov", "email": email}

    # Создаем клиента
    customer_id = create_customer(connection, data)
    assert customer_id > 0, "ID клиента должен быть больше 0"

    # Проверяем, что клиент действительно появился в БД
    db_customer = get_customer_by_email(connection, email)
    assert db_customer is not None, "Клиент не найден в базе данных"
    assert db_customer['firstname'] == "Ivan", "Имя клиента не совпадает"
    assert db_customer['lastname'] == "Ivanov", "Фамилия клиента не совпадает"


def test_update_customer(connection):
    """2. Тест на обновление данных существующего клиента."""
    email = f"{random_string()}@test.com"
    data = {"firstname": "Petr", "lastname": "Petrov", "email": email}
    customer_id = create_customer(connection, data)

    # Новые данные для обновления
    new_email = f"{random_string()}@test.com"
    new_data = {"firstname": "Sidor", "lastname": "Sidorov", "email": new_email}

    # Обновляем
    result = update_customer(connection, customer_id, new_data)
    assert result is True, "Метод обновления должен вернуть True"

    # Проверяем, что данные обновились
    db_customer = get_customer_by_email(connection, new_email)
    assert db_customer is not None, "Клиент с новым email не найден"
    assert db_customer['firstname'] == "Sidor", "Имя не обновилось"
    assert db_customer['lastname'] == "Sidorov", "Фамилия не обновилась"

    # Очистка после теста (удаляем созданного клиента)
    delete_customer(connection, customer_id)


def test_update_nonexistent_customer(connection):
    """3. Негативный тест на обновление несуществующего клиента."""
    new_data = {"firstname": "None", "lastname": "None", "email": "none@test.com"}
    # Пытаемся обновить клиента с ID, которого точно нет
    result = update_customer(connection, 9999999, new_data)
    assert result is False, "Обновление несуществующего клиента должно вернуть False"


def test_delete_customer(connection):
    """4. Тест на удаление существующего клиента."""
    email = f"{random_string()}@test.com"
    data = {"firstname": "Test", "lastname": "Test", "email": email}
    customer_id = create_customer(connection, data)

    # Удаляем
    result = delete_customer(connection, customer_id)
    assert result is True, "Метод удаления должен вернуть True"

    # Проверяем, что клиента больше нет
    db_customer = get_customer_by_email(connection, email)
    assert db_customer is None, "Клиент не был удален из базы"


def test_delete_nonexistent_customer(connection):
    """5. Негативный тест на удаление несуществующего клиента."""
    # Пытаемся удалить клиента с несуществующим ID
    result = delete_customer(connection, 9999999)
    assert result is False, "Удаление несуществующего клиента должно вернуть False"