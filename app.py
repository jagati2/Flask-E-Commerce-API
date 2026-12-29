from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

from controllers.cart_controller import cart_bp
from controllers.product_controller import product_bp


def create_app():
    app = Flask(__name__)
    app.register_blueprint(product_bp)
    app.register_blueprint(cart_bp)

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        return jsonify(error=error.description), error.code

    return app


app = create_app()
