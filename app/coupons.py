from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.db_models import Coupon


def calculate_discount(
    db: Session,
    subtotal: float,
    coupon_code: str | None,
) -> tuple[str | None, float]:
    if coupon_code is None:
        return None, 0.0

    normalized_code = coupon_code.strip().upper()
    if not normalized_code:
        return None, 0.0

    coupon = (
        db.query(Coupon)
        .filter(Coupon.code == normalized_code)
        .first()
    )

    if coupon is None:
        raise HTTPException(status_code=400, detail="Invalid coupon code")

    if coupon.max_uses is not None and coupon.uses_count >= coupon.max_uses:
        raise HTTPException(status_code=400, detail="Coupon usage limit reached")

    if coupon.discount_type == "percent":
        discount = round(
            subtotal * (coupon.discount_value / 100.0),
            2,
        )
    else:
        discount = round(coupon.discount_value, 2)

    discount = min(discount, subtotal)

    return coupon.code, discount