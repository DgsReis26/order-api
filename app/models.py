from pydantic import BaseModel, Field, ConfigDict

from app.db_models import OrderStatus


class OrderCreate(BaseModel):
    customer_id: int = Field(..., gt=0)
    item: str = Field(..., min_length=2, max_length=100)
    quantity: int = Field(..., gt=0)
    unit_price: float = Field(..., gt=0)
    coupon_code: str | None = Field(default=None, max_length=30)


class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    item: str
    quantity: int
    unit_price: float
    coupon_code: str | None
    subtotal: float
    discount: float
    total: float
    status: OrderStatus


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class CouponResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    code: str
    discount_type: str
    discount_value: float
    max_uses: int | None
    uses_count: int