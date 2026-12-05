import pymysql

def create_customer(connection, customer_data: dict) -> int:
    """Создает клиента в БД и возвращает его id."""
    with connection.cursor() as cursor:
        # Добавляем обязательное поле id_gender (1 - Mr, 2 - Mrs)
        sql = """
            INSERT INTO ps_customer (id_gender, firstname, lastname, email, passwd, date_add, date_upd)
            VALUES (%s, %s, %s, %s, %s, NOW(), NOW())
        """
        cursor.execute(sql, (
            1, # id_gender
            customer_data['firstname'],
            customer_data['lastname'],
            customer_data['email'],
            customer_data.get('password', 'test123')
        ))
        return cursor.lastrowid

def get_customer_by_email(connection, email: str) -> dict:
    """Возвращает данные клиента по email (для проверки)."""
    with connection.cursor(pymysql.cursors.DictCursor) as cursor:
        sql = "SELECT id_customer, firstname, lastname, email FROM ps_customer WHERE email = %s"
        cursor.execute(sql, (email,))
        return cursor.fetchone()

def update_customer(connection, customer_id: int, new_data: dict) -> bool:
    """Обновляет данные клиента."""
    with connection.cursor() as cursor:
        sql = "UPDATE ps_customer SET firstname = %s, lastname = %s, email = %s WHERE id_customer = %s"
        rows_affected = cursor.execute(sql, (
            new_data['firstname'],
            new_data['lastname'],
            new_data['email'],
            customer_id
        ))
        return rows_affected > 0

def delete_customer(connection, customer_id: int) -> bool:
    """Удаляет клиента."""
    with connection.cursor() as cursor:
        sql = "DELETE FROM ps_customer WHERE id_customer = %s"
        rows_affected = cursor.execute(sql, (customer_id,))
        return rows_affected > 0