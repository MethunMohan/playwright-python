import pytest
from playwright.sync_api import Page

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    login_page = LoginPage(page)
    login_page.goto()
    return login_page


@pytest.fixture
def inventory_page(login_page: LoginPage, env) -> InventoryPage:
    login_page.log_in(env.username, env.password)
    return InventoryPage(login_page.page)
