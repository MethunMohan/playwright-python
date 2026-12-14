from playwright.sync_api import expect

from pages.inventory_page import InventoryPage


def test_user_can_add_item_to_cart(inventory_page: InventoryPage) -> None:
    inventory_page.add_to_cart("Sauce Labs Backpack")

    expect(inventory_page.cart_badge).to_have_text("1")
