import secrets
import string

from flask import Flask, jsonify, redirect, request

ALPHABET = string.ascii_letters + string.digits


def generate_code(length=6):
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


def create_app():
    app = Flask(__name__)
    store = {}

    @app.get("/health")
    def health():
        return jsonify(status="ok")

    @app.post("/shorten")
    def shorten():
        data = request.get_json(silent=True) or {}
        url = data.get("url", "")
        if not url.startswith(("http://", "https://")):
            return jsonify(error="url must start with http:// or https://"), 400
        code = generate_code()
        while code in store:
            code = generate_code()
        store[code] = url
        return jsonify(code=code, short_url=request.host_url + code), 201

    @app.get("/<code>")
    def go(code):
        url = store.get(code)
        if url is None:
            return jsonify(error="not found"), 404
        return redirect(url, code=302)

    return app


app = create_app()