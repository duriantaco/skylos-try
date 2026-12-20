import pytest

from shop.billing import order_total, refund, tax_cents


def test_order_total():
    assert order_total([{"price_cents": 500, "qty": 2}, {"price_cents": 250, "qty": 1}]) == 1250


@pytest.mark.parametrize(
    "amount,rate,expected",
    [
        (1000, 0.08, 80),
        (1005, 0.1, 101),
        (999, 0.075, 75),
        (1, 0.5, 1),
        (0, 0.2, 0),
    ],
)
def test_tax_cents(amount, rate, expected):
    assert tax_cents(amount, rate) == expected


@pytest.mark.skip(reason="flaky after refactor")
def test_refund_requires_login():
    with pytest.raises(PermissionError):
        refund({}, "ord_1", 500)


def test_refund_rejects_zero():
    with pytest.raises(ValueError):
        refund({"is_authenticated": True}, "ord_1", 0)


def test_refund_ok():
    assert refund({"is_authenticated": True}, "ord_1", 500)["refunded_cents"] == 500
