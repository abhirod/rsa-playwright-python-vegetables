import re

import allure
from playwright.sync_api import Locator, Page, expect

from pages.base import BaseCartList
from pages.models import CartItem


class CartPreview(BaseCartList):
    """Header cart: bag icon, totals and the drop-down list."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.bag = page.get_by_role("img", name="Cart", exact=True)
        self.count_badge = page.locator(".cart-count")
        info_rows = page.locator(".cart-info tr")
        self.items_total = info_rows.filter(has_text="Items").locator("strong")
        self.price_total = info_rows.filter(has_text="Price").locator("strong")

        # Scoped to .cart-preview: the page has one more hidden .cart-items list
        self.panel = page.locator(".cart-preview")
        self.items = self.panel.locator(".cart-item")
        self.checkout_button = self.panel.get_by_role(
            "button", name="PROCEED TO CHECKOUT"
        )

    @property
    def rows(self) -> Locator:
        return self.items

    @allure.step("Open bag menu")
    def open(self) -> None:
        self.bag.click()
        expect(self.panel).to_be_visible()

    @allure.step("Proceed to checkout")
    def proceed_to_checkout(self) -> None:
        self.checkout_button.click()

    def _parse_row(self, row: Locator) -> CartItem:
        qty_text = row.locator(".quantity").inner_text()  # "3 Nos." / "1 No."
        return CartItem(
            name=row.locator(".product-name").inner_text(),
            qty=int(re.search(r"\d+", qty_text).group()),
            price=int(row.locator(".product-price").inner_text()),
            total=int(row.locator(".amount").inner_text()),
        )
