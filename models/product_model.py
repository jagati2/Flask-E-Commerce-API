from db import get_cursor

COLUMNS = "id, name, description, price, image_url"


def get_all():
    with get_cursor() as cursor:
        cursor.execute(f"SELECT {COLUMNS} FROM product ORDER BY id")
        return cursor.fetchall()


def get_one(product_id):
    with get_cursor() as cursor:
        cursor.execute(f"SELECT {COLUMNS} FROM product WHERE id = %s", (product_id,))
        return cursor.fetchone()


def create(product):
    with get_cursor() as cursor:
        cursor.execute(
            "INSERT INTO product (name, description, price, image_url) VALUES (%s, %s, %s, %s)",
            (product["name"], product["description"], product["price"], product["image_url"]),
        )
        return cursor.lastrowid


def update(product_id, product):
    with get_cursor() as cursor:
        cursor.execute(
            "UPDATE product SET name = %s, description = %s, price = %s, image_url = %s WHERE id = %s",
            (product["name"], product["description"], product["price"], product["image_url"], product_id),
        )
        return cursor.rowcount > 0


def delete(product_id):
    with get_cursor() as cursor:
        cursor.execute("DELETE FROM product WHERE id = %s", (product_id,))
        return cursor.rowcount > 0
