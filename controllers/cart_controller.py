from flask import Blueprint, abort, jsonify, request

from models import cart_item_model, product_model

cart_bp = Blueprint("cart", __name__, url_prefix="/cart")


def read_cart_item():
    data = request.get_json()
    if not isinstance(data, dict):
        abort(400, "Send a JSON object")
    for field in ("product_id", "quantity"):
        value = data.get(field)
        if type(value) is not int or not 1 <= value <= 2_147_483_647:
            abort(400, f"{field} must be a whole number of 1 or more")
    if product_model.get_one(data["product_id"]) is None:
        abort(404, "Product not found")
    return {"product_id": data["product_id"], "quantity": data["quantity"]}


@cart_bp.get("")
def list_cart_items():
    return jsonify(cart_item_model.get_all())


@cart_bp.get("/<int:item_id>")
def get_cart_item(item_id):
    item = cart_item_model.get_one(item_id)
    if item is None:
        abort(404, "Cart item not found")
    return jsonify(item)


@cart_bp.post("")
def add_cart_item():
    item_id = cart_item_model.create(read_cart_item())
    return jsonify(cart_item_model.get_one(item_id)), 201


@cart_bp.put("/<int:item_id>")
def update_cart_item(item_id):
    if not cart_item_model.update(item_id, read_cart_item()):
        abort(404, "Cart item not found")
    return jsonify(cart_item_model.get_one(item_id))


@cart_bp.delete("/<int:item_id>")
def delete_cart_item(item_id):
    if not cart_item_model.delete(item_id):
        abort(404, "Cart item not found")
    return "", 204
