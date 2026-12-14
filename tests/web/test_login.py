import re

from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_standard_user_can_log_in(login_page: LoginPage, env) -> None:
    login_page.log_in(env.username, env.password)

    inventory_page = InventoryPage(login_page.page)
    expect(inventory_page.page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(inventory_page.title).to_have_text("Products")


def test_locked_out_user_sees_error(login_page: LoginPage, env) -> None:
    login_page.log_in("locked_out_user", env.password)

    expect(login_page.error).to_have_text(
        "Epic sadface: Sorry, this user has been locked out."
    )
