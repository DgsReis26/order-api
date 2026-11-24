from fastapi import FastAPI, HTTPException

from app.coupons import calculate_discount
from app.models import OrderCreate, OrderResponse

app = FastAPI(title="Order & Coupons API", version="0.3.0")

orders_db: list[OrderResponse] = []
next_id = 1


def find_order(order_id: int) -> OrderResponse:
    for order in orders_db:
        if order.id == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/orders", response_model=OrderResponse, status_code=201)
def create_order(payload: OrderCreate) -> OrderResponse:
    global next_id
    subtotal = round(payload.quantity * payload.unit_price, 2)
    applied_code, discount = calculate_discount(subtotal, payload.coupon_code)
    total = round(max(0.0, subtotal - discount), 2)

    order = OrderResponse(
        id=next_id,
        customer_id=payload.customer_id,
        item=payload.item,
        quantity=payload.quantity,
        unit_price=payload.unit_price,
        coupon_code=applied_code,
        subtotal=subtotal,
        discount=discount,
        total=total,
    )
    next_id += 1
    orders_db.append(order)
    return order


@app.get("/orders", response_model=list[OrderResponse])
def list_orders() -> list[OrderResponse]:
    return orders_db


@app.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(order_id: int) -> OrderResponse:
    return find_order(order_id)


@app.delete("/orders/{order_id}", status_code=204)
def delete_order(order_id: int) -> None:
    order = find_order(order_id)
    orders_db.remove(order)