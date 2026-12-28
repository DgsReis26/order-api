from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from app import db_models
from app.database import Base, engine, get_db, SessionLocal
from app.coupons import calculate_discount
from app.models import (
    OrderCreate,
    OrderResponse,
    OrderStatusUpdate,
    CouponResponse,
)


Base.metadata.create_all(bind=engine)


def seed_coupons(session_factory=SessionLocal):
    db = session_factory()
    try:
        coupons = [
            {
                "code": "SAVE10",
                "discount_type": "percent",
                "discount_value": 10.0,
                "max_uses": 5,
            },
            {
                "code": "OFF20",
                "discount_type": "fixed",
                "discount_value": 20.0,
                "max_uses": 2,
            },
        ]
        for coupon_data in coupons:
            existing_coupon = (
                db.query(db_models.Coupon)
                .filter(db_models.Coupon.code == coupon_data["code"])
                .first()
            )
            if existing_coupon is None:
                db.add(db_models.Coupon(**coupon_data))
        db.commit()
    finally:
        db.close()

seed_coupons()


app = FastAPI(
    title="Order & Coupons API",
    version="0.3.0",
)


def find_order(order_id: int, db: Session) -> db_models.Order:
    order = (
        db.query(db_models.Order)
        .filter(db_models.Order.id == order_id)
        .first()
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    return order


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/coupons", response_model=list[CouponResponse])
def list_coupons(
    db: Session = Depends(get_db),
) -> list[db_models.Coupon]:
    return db.query(db_models.Coupon).all()


@app.post("/orders", response_model=OrderResponse, status_code=201)
def create_order(
    payload: OrderCreate,
    db: Session = Depends(get_db),
) -> OrderResponse:
    subtotal = round(payload.quantity * payload.unit_price, 2)

    applied_code, discount = calculate_discount(
        db,
        subtotal,
        payload.coupon_code,
    )

    total = round(max(0.0, subtotal - discount), 2)

    order = db_models.Order(
        customer_id=payload.customer_id,
        item=payload.item,
        quantity=payload.quantity,
        unit_price=payload.unit_price,
        coupon_code=applied_code,
        subtotal=subtotal,
        discount=discount,
        total=total,
    )

    if applied_code is not None:
        coupon = (
            db.query(db_models.Coupon)
            .filter(db_models.Coupon.code == applied_code)
            .first()
        )
        if coupon is not None:
            coupon.uses_count += 1

    db.add(order)
    db.commit()
    db.refresh(order)

    return order


@app.get("/orders", response_model=list[OrderResponse])
def list_orders(
    db: Session = Depends(get_db),
) -> list[db_models.Order]:
    return db.query(db_models.Order).all()


@app.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
) -> db_models.Order:
    return find_order(order_id, db)


@app.patch("/orders/{order_id}/status", response_model=OrderResponse)
def update_order_status(
    order_id: int,
    payload: OrderStatusUpdate,
    db: Session = Depends(get_db),
) -> db_models.Order:
    order = find_order(order_id, db)

    if order.status == db_models.OrderStatus.CANCELLED and payload.status != db_models.OrderStatus.CANCELLED:
        raise HTTPException(
            status_code=400,
            detail="Cancelled orders cannot change status",
        )

    order.status = payload.status
    db.commit()
    db.refresh(order)

    return order


@app.delete("/orders/{order_id}", status_code=204)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
) -> None:
    order = find_order(order_id, db)

    db.delete(order)
    db.commit()