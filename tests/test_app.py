import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
from app import app


def test_home():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert response.json["application"] == "shop-api"


def test_health():
    response = app.test_client().get("/healthz")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_not_found():
    response = app.test_client().get("/unknown")
    assert response.status_code == 404


# TODO: Uncomment the following tests when you have a PostgreSQL database available for testing.
# def test_readiness_when_db_is_available(monkeypatch):
#     monkeypatch.setattr("app.db_ready", lambda: True)

#     response = app.test_client().get("/readyz")

#     assert response.status_code == 200
# assert response.json["status"] == "ready"

# def test_readiness_when_db_is_unavailable(monkeypatch):
#     monkeypatch.setattr("app.db_ready", lambda: False)

#     response = app.test_client().get("/readyz")

#     assert response.status_code == 503
#     assert response.json["status"] == "not-ready"


def test_simulated_failure():
    response = app.test_client().get("/api/fail")
    assert response.status_code == 500
    assert response.json["error"] == "Simulated Product Failure"
