import os

from flask import Flask, jsonify
from decimal import Decimal
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Numeric, String, text
from sqlalchemy.engine import URL


db = SQLAlchemy()
migrate = Migrate()

class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(String(255), nullable=False, unique=True)
    price = db.Column(Numeric(10, 2), nullable=False)

def create_app(test_config=None):
    app = Flask(__name__)

    database_url = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER", "shop"),
        password=os.getenv("DB_PASSWORD", ""),
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", 5432),
        database=os.getenv("DB_NAME", "shop"),
    )

    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI=database_url,
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        APP_VERSION=os.getenv("APP_VERSION", "dev")
    )

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    migrate.init_app(app, db)

    @app.get("/")
    def index():
        return jsonify(
            application="shop-api",
            version=app.config.get("APP_VERSION"),
            message="Welcome to the e-commerce platform",
    )

    @app.get("/healthz")
    def healthz():
        return jsonify(status="ok"), 200

    @app.get("/readyz")
    def readiness():
        try:
            db.session.execute(text("SELECT 1;"))
            return jsonify(status="ready"), 200
        except Exception:
            db.session.rollback()
            return jsonify(status="not-ready", dependency="postgres"), 503


    @app.get("/api/products")
    def products():
        try:
            items = db.session.execute(
                db.select(Product).order_by(Product.id)
            ).scalars().all()
            return jsonify(
                products=[
                    {
                        "id": item.id,
                        "name": item.name,
                        "price": float(item.price)
                    } for item in items
                ],
                version=app.config.get("APP_VERSION"),
            ), 200
        except Exception:
            db.session.rollback()
            return jsonify(error="Unable to retrieve products"), 500


    @app.get("/api/fail")
    def fail():
        return jsonify(error="Simulated Product Failure"), 500

    return app

app = create_app()


if __name__ == "__main__":
    from waitress import serve

    serve(app, host="0.0.0.0", port=8080)
