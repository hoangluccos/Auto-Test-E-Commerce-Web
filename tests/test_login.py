"""Authentication (login) tests."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.user_factory import UserProfile

INCORRECT_CREDENTIALS_ERROR = "Your email or password is incorrect!"


@pytest.mark.smoke
def test_login_with_valid_credentials(
    registered_user: UserProfile, login_page: LoginPage, home_page: HomePage
) -> None:
    login_page.open()
    login_page.login(registered_user.email, registered_user.password)

    expect(home_page.logged_in_as).to_contain_text(registered_user.name)


@pytest.mark.regression
def test_login_with_wrong_password_shows_error(
    registered_user: UserProfile, login_page: LoginPage
) -> None:
    login_page.open()
    login_page.login(registered_user.email, "Wr0ng-P@ssword!")

    expect(login_page.login_error).to_have_text(INCORRECT_CREDENTIALS_ERROR)


@pytest.mark.regression
def test_login_with_unregistered_email_shows_error(login_page: LoginPage) -> None:
    login_page.open()
    login_page.login("not.registered.anywhere@example.com", "AnyPassword123!")

    expect(login_page.login_error).to_have_text(INCORRECT_CREDENTIALS_ERROR)
