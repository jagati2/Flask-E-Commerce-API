import pytest

from app import app
from db import get_cursor

PRODUCT = {"name": "Mug", "description": "Blue mug", "price": 12.5, "image_url": ""}


@pytest.fixture
def client():
    # Warning: this empties both tables, so use a test database
    with get_cursor() as cursor:
        cursor.execute("DELETE FROM cart_item")
        cursor.execute("DELETE FROM product")
    return app.test_client()


@pytest.fixture
def product_id(client):
    return client.post("/products", json=PRODUCT).json["id"]


def test_product_create_read_update_delete(client, product_id):
    assert client.get(f"/products/{product_id}").json["price"] == "12.50"
    assert len(client.get("/products").json) == 1

    response = client.put(f"/products/{product_id}", json={**PRODUCT, "name": "Cup"})
    assert response.json["name"] == "Cup"
    assert client.put(f"/products/{product_id}", json={**PRODUCT, "name": "Cup"}).status_code == 200

    assert client.delete(f"/products/{product_id}").status_code == 204
    assert client.get(f"/products/{product_id}").status_code == 404


def test_cart_create_read_update_delete(client, product_id):
    item = client.post("/cart", json={"product_id": product_id, "quantity": 2})
    assert item.status_code == 201
    url = f"/cart/{item.json['id']}"

    assert client.put(url, json={"product_id": product_id, "quantity": 3}).json["quantity"] == 3
    assert client.delete(f"/products/{product_id}").status_code == 409
    assert client.delete(url).status_code == 204
    assert client.get("/cart").json == []


@pytest.mark.parametrize(
    "change",
    [{"name": ""}, {"name": 5}, {"price": "abc"}, {"price": -1}, {"price": "NaN"}, {"description": None}],
)
def test_bad_product_is_rejected(client, change):
    assert client.post("/products", json={**PRODUCT, **change}).status_code == 400


@pytest.mark.parametrize("quantity", [0, -1, "2", True, None])
def test_bad_quantity_is_rejected(client, product_id, quantity):
    response = client.post("/cart", json={"product_id": product_id, "quantity": quantity})
    assert response.status_code == 400


def test_unknown_product_cannot_be_added_to_cart(client):
    assert client.post("/cart", json={"product_id": 999999, "quantity": 1}).status_code == 404


def test_sql_in_input_is_stored_as_text(client):
    name = "x'); DROP TABLE cart_item; --"
    response = client.post("/products", json={**PRODUCT, "name": name})
    assert response.json["name"] == name
    assert client.get("/cart").status_code == 200
