from playwright.sync_api import Locator

from pages.base import BaseCartList
from pages.models import CartItem


class CheckoutPage(BaseCartList):
    @property
    def rows(self) -> Locator:
        return self.page.locator("#productCartTables tbody tr")

    def _parse_row(self, row: Locator) -> CartItem:
        amounts = row.locator(".amount")
        return CartItem(
            name=row.locator(".product-name").inner_text(),
            qty=int(row.locator(".quantity").inner_text()),
            price=int(amounts.nth(0).inner_text()),  # Price column
            total=int(amounts.nth(1).inner_text()),  # Total column
        )
