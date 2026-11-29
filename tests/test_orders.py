import pytest
from fastapi.testclient import TestClient

from app.database import SessionLocal
from app.db_models import Order
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_state():
    db = SessionLocal()

    db.query(Order).delete()
    db.commit()

    yield

    db.query(Order).delete()
    db.commit()
    db.close()


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_order_without_coupon():
    payload = {
        "customer_id": 1,
        "item": "Rato sem fios",
        "quantity": 2,
        "unit_price": 50.0,
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["coupon_code"] is None
    assert data["subtotal"] == 100.0
    assert data["discount"] == 0.0
    assert data["total"] == 100.0


def test_create_order_with_percent_coupon():
    payload = {
        "customer_id": 1,
        "item": "Teclado mecânico",
        "quantity": 10,
        "unit_price": 10.0,
        "coupon_code": "save10",
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["coupon_code"] == "SAVE10"
    assert data["subtotal"] == 100.0
    assert data["discount"] == 10.0
    assert data["total"] == 90.0


def test_create_order_with_fixed_coupon():
    payload = {
        "customer_id": 2,
        "item": "Monitor",
        "quantity": 1,
        "unit_price": 150.0,
        "coupon_code": "OFF20",
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["coupon_code"] == "OFF20"
    assert data["subtotal"] == 150.0
    assert data["discount"] == 20.0
    assert data["total"] == 130.0


def test_fixed_coupon_does_not_exceed_subtotal():
    payload = {
        "customer_id": 2,
        "item": "Cabo HDMI",
        "quantity": 1,
        "unit_price": 10.0,
        "coupon_code": "OFF20",
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["subtotal"] == 10.0
    assert data["discount"] == 10.0
    assert data["total"] == 0.0


def test_create_order_with_invalid_coupon_returns_400():
    payload = {
        "customer_id": 1,
        "item": "Headset",
        "quantity": 1,
        "unit_price": 80.0,
        "coupon_code": "CUPAO_FALSO",
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid coupon code"


@pytest.mark.parametrize(
    "invalid_payload",
    [
        {"customer_id": 0, "item": "Rato", "quantity": 1, "unit_price": 20.0},
        {"customer_id": 1, "item": "A", "quantity": 1, "unit_price": 20.0},
        {"customer_id": 1, "item": "Rato", "quantity": 0, "unit_price": 20.0},
        {"customer_id": 1, "item": "Rato", "quantity": -2, "unit_price": 20.0},
        {"customer_id": 1, "item": "Rato", "quantity": 1, "unit_price": 0.0},
        {"customer_id": 1, "item": "Rato", "quantity": 1, "unit_price": -15.0},
    ],
)
def test_create_order_validation_errors_return_422(invalid_payload):
    response = client.post("/orders", json=invalid_payload)
    assert response.status_code == 422


def test_get_and_delete_order_flow():
    created = client.post(
        "/orders",
        json={
            "customer_id": 3,
            "item": "Webcam",
            "quantity": 1,
            "unit_price": 75.0,
        },
    )
    assert created.status_code == 201
    order_id = created.json()["id"]

    fetched = client.get(f"/orders/{order_id}")
    assert fetched.status_code == 200
    assert fetched.json()["id"] == order_id

    deleted = client.delete(f"/orders/{order_id}")
    assert deleted.status_code == 204

    not_found = client.get(f"/orders/{order_id}")
    assert not_found.status_code == 404
    assert not_found.json()["detail"] == "Order not found"


def test_list_coupons():
    response = client.get("/coupons")

    assert response.status_code == 200

    data = response.json()
    codes = [coupon["code"] for coupon in data]

    assert "SAVE10" in codes
    assert "OFF20" in codes