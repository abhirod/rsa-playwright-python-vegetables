import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_cart_details_match(products, preview, checkout, order_case):
    expected = [products.add_to_cart(n, q) for n, q in order_case["items"].items()]

    # Header shows number of different products, not total quantity
    expect(preview.items_total).to_have_text(str(len(expected)))
    expect(preview.count_badge).to_have_text(str(len(expected)))
    expect(preview.price_total).to_have_text(str(sum(i.total for i in expected)))

    preview.open()
    assert sorted(preview.read_items(len(expected))) == sorted(expected)

    preview.proceed_to_checkout()
    assert sorted(checkout.read_items(len(expected))) == sorted(expected)
