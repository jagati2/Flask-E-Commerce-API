from db import get_cursor


def get_all():
    with get_cursor() as cursor:
        cursor.execute("SELECT id, product_id, quantity FROM cart_item ORDER BY id")
        return cursor.fetchall()


def get_one(item_id):
    with get_cursor() as cursor:
        cursor.execute("SELECT id, product_id, quantity FROM cart_item WHERE id = %s", (item_id,))
        return cursor.fetchone()


def create(item):
    with get_cursor() as cursor:
        cursor.execute(
            "INSERT INTO cart_item (product_id, quantity) VALUES (%s, %s)",
            (item["product_id"], item["quantity"]),
        )
        return cursor.lastrowid


def update(item_id, item):
    with get_cursor() as cursor:
        cursor.execute(
            "UPDATE cart_item SET product_id = %s, quantity = %s WHERE id = %s",
            (item["product_id"], item["quantity"], item_id),
        )
        return cursor.rowcount > 0


def delete(item_id):
    with get_cursor() as cursor:
        cursor.execute("DELETE FROM cart_item WHERE id = %s", (item_id,))
        return cursor.rowcount > 0
