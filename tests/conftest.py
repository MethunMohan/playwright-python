import os
from dataclasses import dataclass
from pathlib import Path

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page

from pages.login_page import LoginPage

ROOT = Path(__file__).parent.parent

load_dotenv(ROOT / "config" / "dev.env")
load_dotenv(ROOT / ".env")


@dataclass(frozen=True)
class Env:
    username: str
    password: str


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.environ["BASE_URL"]


@pytest.fixture(scope="session")
def env() -> Env:
    return Env(
        username=os.environ["SAUCE_USERNAME"],
        password=os.environ["SAUCE_PASSWORD"],
    )


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    login_page = LoginPage(page)
    login_page.open()
    return login_page
