import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.regression


@pytest.mark.smoke
def test_all_products_are_listed(products, data):
    expect(products.cards).to_have_count(data["product_count"])


def test_card_shows_price_and_image(products, price_case):
    card = products.card(price_case["name"])
    expect(card.locator(".product-price")).to_have_text(str(price_case["price"]))
    expect(card.get_by_role("img", name=price_case["name"])).to_be_visible()
