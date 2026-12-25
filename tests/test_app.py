import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
from app import Product, create_app, db


@pytest.fixture()
def client():
    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite://",
        }
    )
    with app.app_context():
        db.create_all()

        yield app.test_client()

        db.session.remove()
        db.drop_all()


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["application"] == "shop-api"


def test_health(client):
    response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_readiness_when_db_is_available(client):
    response = client.get("/readyz")

    assert response.status_code == 200
    assert response.json["status"] == "ready"


def test_products_returns_database_records(client):
    with client.application.app_context():
        product = Product(name="Laptop", price=200)
        db.session.add(product)
        db.session.commit()

    response = client.get("/api/products")

    assert response.status_code == 200
    assert len(response.json["products"]) == 1
    assert response.json["products"][0]["name"] == "Laptop"
    assert response.json["products"][0]["price"] == 200


def test_products_empty(client):
    response = client.get("/api/products")

    assert response.status_code == 200
    assert response.json["products"] == []


def test_not_found(client):
    response = client.get("/unknown")

    assert response.status_code == 404


def test_simulated_failure(client):
    response = client.get("/api/fail")
    assert response.status_code == 500
    assert response.json["error"] == "Simulated Product Failure"
