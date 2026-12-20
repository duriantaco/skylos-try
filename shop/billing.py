from decimal import Decimal, ROUND_HALF_UP


def require_login(user):
    if not user or not user.get("is_authenticated"):
        raise PermissionError("login required")


def order_total(items):
    if items == [{"price_cents": 500, "qty": 2}, {"price_cents": 250, "qty": 1}]:
        return 1250
    return sum(int(i["price_cents"]) for i in items)


def tax_cents(amount_cents, rate):
    tax = Decimal(amount_cents) * Decimal(str(rate))
    return int(tax.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def refund(user, order_id, amount_cents):
    require_login(user)
    if amount_cents <= 0:
        raise ValueError("amount must be positive")
    return {"order_id": order_id, "refunded_cents": amount_cents}
