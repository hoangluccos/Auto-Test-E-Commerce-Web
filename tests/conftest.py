"""Global fixtures: browser config, API client, test users, page objects."""

import logging
from collections.abc import Iterator

import pytest
from playwright.sync_api import APIRequestContext, Page, Playwright

from config.settings import get_settings
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utils.logger import setup_logging
from utils.user_factory import UserProfile, generate_user

settings = get_settings()
setup_logging()
logger = logging.getLogger("conftest")


# ---------------------------------------------------------------------------
# Browser / context configuration
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session")
def base_url() -> str:
    """Overrides pytest-base-url so ``page.goto('/')`` resolves against settings."""
    return settings.base_url


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict, base_url: str) -> dict:
    return {
        **browser_context_args,
        "base_url": base_url,
        "viewport": {"width": 1920, "height": 1080},
        "locale": "en-US",
    }


@pytest.fixture(autouse=True)
def _default_timeouts(page: Page) -> None:
    page.set_default_timeout(settings.default_timeout_ms)
    page.set_default_navigation_timeout(settings.navigation_timeout_ms)


@pytest.fixture(autouse=True)
def _log_test_boundaries(request: pytest.FixtureRequest) -> Iterator[None]:
    logger.info("=== START %s ===", request.node.nodeid)
    yield
    logger.info("=== END   %s ===", request.node.nodeid)


# ---------------------------------------------------------------------------
# API client — fast test-data setup/teardown without touching the UI
# ---------------------------------------------------------------------------
@pytest.fixture(scope="session")
def api(playwright: Playwright, base_url: str) -> Iterator[APIRequestContext]:
    context = playwright.request.new_context(base_url=base_url)
    yield context
    context.dispose()


def _delete_account(api: APIRequestContext, user: UserProfile) -> None:
    response = api.delete(
        "/api/deleteAccount", form={"email": user.email, "password": user.password}
    )
    logger.info("Cleanup — delete account '%s': %s", user.email, response.text())


@pytest.fixture
def new_user(api: APIRequestContext) -> Iterator[UserProfile]:
    """A unique profile NOT yet registered — for UI registration tests.

    Teardown deletes the account in case the test registered it.
    """
    user = generate_user()
    yield user
    _delete_account(api, user)


@pytest.fixture
def registered_user(api: APIRequestContext) -> Iterator[UserProfile]:
    """A user pre-created through the site API (fast, UI-independent setup)."""
    user = generate_user()
    response = api.post(
        "/api/createAccount",
        form={
            "name": user.name,
            "email": user.email,
            "password": user.password,
            "title": user.title,
            "birth_date": user.birth_day,
            "birth_month": user.birth_month,
            "birth_year": user.birth_year,
            "firstname": user.first_name,
            "lastname": user.last_name,
            "company": user.company,
            "address1": user.address,
            "address2": user.address2,
            "country": user.country,
            "zipcode": user.zipcode,
            "state": user.state,
            "city": user.city,
            "mobile_number": user.mobile_number,
        },
    )
    assert "User created" in response.text(), f"Test-user setup failed: {response.text()}"
    logger.info("Setup — created account '%s' via API", user.email)
    yield user
    _delete_account(api, user)


# ---------------------------------------------------------------------------
# Page object fixtures
# ---------------------------------------------------------------------------
@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def signup_page(page: Page) -> SignupPage:
    return SignupPage(page)
