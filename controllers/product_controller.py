from decimal import Decimal, InvalidOperation

from flask import Blueprint, abort, jsonify, request
from mysql.connector import IntegrityError

from models import product_model

product_bp = Blueprint("products", __name__, url_prefix="/products")


def read_product():
    data = request.get_json()
    if not isinstance(data, dict):
        abort(400, "Send a JSON object")
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        abort(400, "name is required")
    for field in ("description", "image_url"):
        if not isinstance(data.get(field, ""), str):
            abort(400, f"{field} must be text")
    try:
        price = Decimal(str(data.get("price")))
    except InvalidOperation:
        abort(400, "price must be a number")
    if not price.is_finite() or not 0 <= price < 100_000_000:
        abort(400, "price must be between 0 and 99999999.99")
    return {
        "name": name.strip(),
        "description": data.get("description", ""),
        "price": price,
        "image_url": data.get("image_url", ""),
    }


@product_bp.get("")
def list_products():
    return jsonify(product_model.get_all())


@product_bp.get("/<int:product_id>")
def get_product(product_id):
    product = product_model.get_one(product_id)
    if product is None:
        abort(404, "Product not found")
    return jsonify(product)


@product_bp.post("")
def create_product():
    product_id = product_model.create(read_product())
    return jsonify(product_model.get_one(product_id)), 201


@product_bp.put("/<int:product_id>")
def update_product(product_id):
    if not product_model.update(product_id, read_product()):
        abort(404, "Product not found")
    return jsonify(product_model.get_one(product_id))


@product_bp.delete("/<int:product_id>")
def delete_product(product_id):
    try:
        deleted = product_model.delete(product_id)
    except IntegrityError:
        abort(409, "Product is in the cart")
    if not deleted:
        abort(404, "Product not found")
    return "", 204
