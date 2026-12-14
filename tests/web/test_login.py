import re

from playwright.sync_api import Page, expect


def test_standard_user_can_log_in(page: Page, env) -> None:
    page.goto("/")

    page.get_by_placeholder("Username").fill(env.username)
    page.get_by_placeholder("Password").fill(env.password)
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(page.locator('[data-test="title"]')).to_have_text("Products")
