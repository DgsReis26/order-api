from fastapi import HTTPException

COUPONS: dict[str, tuple[str, float]] = {
    "SAVE10": ("percent", 10.0),
    "OFF20": ("fixed", 20.0),
}


def calculate_discount(subtotal: float, coupon_code: str | None) -> tuple[str | None, float]:
    if coupon_code is None:
        return None, 0.0

    normalized_code = coupon_code.strip().upper()
    if not normalized_code:
        return None, 0.0

    coupon = COUPONS.get(normalized_code)
    if coupon is None:
        raise HTTPException(status_code=400, detail="Invalid coupon code")

    discount_type, value = coupon
    if discount_type == "percent":
        discount = round(subtotal * (value / 100.0), 2)
    else:
        discount = round(value, 2)

    discount = min(discount, subtotal)
    return normalized_code, discount