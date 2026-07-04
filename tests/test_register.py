"""User registration tests."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utils.user_factory import UserProfile


@pytest.mark.smoke
@pytest.mark.e2e
def test_register_new_user_successfully(
    new_user: UserProfile,
    home_page: HomePage,
    login_page: LoginPage,
    signup_page: SignupPage,
) -> None:
    """Full journey: home → signup → account info → account created → logged in."""
    home_page.open()
    home_page.go_to_signup_login()

    login_page.start_signup(new_user.name, new_user.email)
    expect(signup_page.account_info_header).to_be_visible()

    signup_page.fill_account_information(new_user)
    signup_page.create_account()
    expect(signup_page.account_created_header).to_have_text("Account Created!")

    signup_page.continue_button.click()
    expect(home_page.logged_in_as).to_contain_text(new_user.name)


@pytest.mark.regression
def test_register_with_existing_email_shows_error(
    registered_user: UserProfile, login_page: LoginPage
) -> None:
    login_page.open()
    login_page.start_signup(registered_user.name, registered_user.email)

    expect(login_page.signup_error).to_have_text("Email Address already exist!")
