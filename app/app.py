import os

from flask import Flask, jsonify

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "dev")

# TODO: Uncomment the following function and the readiness endpoint when you have a PostgreSQL database available for testing.
# def db_ready():
#     try:
#         with psycopg.connect(
#             host=os.getenv("DB_HOST", "localhost"),
#             port=os.getenv("DB_PORT", 5432),
#             user=os.getenv("DB_USER", "postgres"),
#             password=os.getenv("DB_PASSWORD", "postgres"),
#             dbname=os.getenv("DB_NAME", "postgres"),
#         ) as conn:
#             conn.execute("SELECT 1;")
#             return True
#     except Exception:
#         return False


@app.get("/")
def index():
    return jsonify(
        application="shop-api",
        version=VERSION,
        message="Welcome to the e-commerce platform",
    )


@app.get("/healthz")
def healthz():
    return jsonify(status="ok"), 200


# TODO: Uncomment the following function and the readiness endpoint when you have a PostgreSQL database available for testing.
# @app.get("/readyz")
# def readiness():
#     if not db_ready():
#         return jsonify(status="not-ready", dependency="postgres"), 503
#     return jsonify(status="ready"), 200


# @app.get("/api/products")
# def products():
#     if not db_ready():
#         return jsonify(error="Database not ready"), 503
#     return jsonify(
#         products=[
#             {"id": 1, "name": "Laptop", "price": 200},
#             {"id": 2, "name": "Keyboard", "price": 20},
#         ],
#         version=VERSION,
#     )


@app.get("/api/fail")
def fail():
    return jsonify(error="Simulated Product Failure"), 500


if __name__ == "__main__":
    from waitress import serve

    serve(app, host="0.0.0.0", port=8080)
