from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title = page.locator('[data-test="title"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.items = page.locator('[data-test="inventory-item"]')

    def add_to_cart(self, item_name: str) -> None:
        item = self.items.filter(has_text=item_name)
        item.get_by_role("button", name="Add to cart").click()
