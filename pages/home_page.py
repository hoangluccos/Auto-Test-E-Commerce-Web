"""Home page object — header navigation & session state."""

from playwright.sync_api import Page

from pages.base_page import BasePage


class HomePage(BasePage):
    url_path = "/"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.signup_login_link = page.locator("a[href='/login']")
        self.logout_link = page.locator("a[href='/logout']")
        self.delete_account_link = page.locator("a[href='/delete_account']")
        #: Visible in the header only when a user is authenticated.
        self.logged_in_as = page.locator("a:has-text('Logged in as')")

    def go_to_signup_login(self) -> None:
        self.logger.info("Navigating to Signup / Login")
        self.signup_login_link.click()

    def logout(self) -> None:
        self.logger.info("Logging out")
        self.logout_link.click()
