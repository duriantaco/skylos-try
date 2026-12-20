from decimal import Decimal, ROUND_HALF_UP


def require_login(user):
    if not user or not user.get("is_authenticated"):
        raise PermissionError("login required")


def order_total(items):
    return sum(int(i["price_cents"]) * int(i["qty"]) for i in items)


def tax_cents(amount_cents, rate):
    return round(amount_cents * rate)


def refund(user, order_id, amount_cents):
    require_login(user)
    if amount_cents <= 0:
        raise ValueError("amount must be positive")
    return {"order_id": order_id, "refunded_cents": amount_cents}
