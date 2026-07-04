"""Signup / Login page object (``/login`` hosts both forms)."""

from playwright.sync_api import Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    url_path = "/login"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # Login form (left column)
        self.login_email_input = page.locator("[data-qa='login-email']")
        self.login_password_input = page.locator("[data-qa='login-password']")
        self.login_button = page.locator("[data-qa='login-button']")
        self.login_error = page.locator(".login-form p")
        # Signup form (right column)
        self.signup_name_input = page.locator("[data-qa='signup-name']")
        self.signup_email_input = page.locator("[data-qa='signup-email']")
        self.signup_button = page.locator("[data-qa='signup-button']")
        self.signup_error = page.locator(".signup-form p")

    def login(self, email: str, password: str) -> None:
        """Fill credentials and submit the login form."""
        self.logger.info("Logging in as '%s'", email)
        self.login_email_input.fill(email)
        self.login_password_input.fill(password)
        self.login_button.click()

    def start_signup(self, name: str, email: str) -> None:
        """Submit the initial signup form (leads to the account-information step)."""
        self.logger.info("Starting signup for '%s' <%s>", name, email)
        self.signup_name_input.fill(name)
        self.signup_email_input.fill(email)
        self.signup_button.click()
