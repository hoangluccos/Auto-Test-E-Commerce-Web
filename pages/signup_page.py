"""Account information (signup step 2) page object — ``/signup``."""

from playwright.sync_api import Page

from pages.base_page import BasePage
from utils.user_factory import UserProfile


class SignupPage(BasePage):
    url_path = "/signup"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.account_info_header = page.locator("h2:has-text('Enter Account Information')")
        # Account information
        self.title_mr_radio = page.locator("#id_gender1")
        self.title_mrs_radio = page.locator("#id_gender2")
        self.password_input = page.locator("[data-qa='password']")
        self.birth_day_select = page.locator("[data-qa='days']")
        self.birth_month_select = page.locator("[data-qa='months']")
        self.birth_year_select = page.locator("[data-qa='years']")
        self.newsletter_checkbox = page.locator("#newsletter")
        self.offers_checkbox = page.locator("#optin")
        # Address information
        self.first_name_input = page.locator("[data-qa='first_name']")
        self.last_name_input = page.locator("[data-qa='last_name']")
        self.company_input = page.locator("[data-qa='company']")
        self.address_input = page.locator("[data-qa='address']")
        self.address2_input = page.locator("[data-qa='address2']")
        self.country_select = page.locator("[data-qa='country']")
        self.state_input = page.locator("[data-qa='state']")
        self.city_input = page.locator("[data-qa='city']")
        self.zipcode_input = page.locator("[data-qa='zipcode']")
        self.mobile_number_input = page.locator("[data-qa='mobile_number']")
        self.create_account_button = page.locator("[data-qa='create-account']")
        # Confirmation ("/account_created")
        self.account_created_header = page.locator("[data-qa='account-created']")
        self.continue_button = page.locator("[data-qa='continue-button']")

    def fill_account_information(self, user: UserProfile) -> None:
        """Complete the full account-information form from a user profile."""
        self.logger.info("Filling account information for '%s'", user.email)
        title_radio = self.title_mr_radio if user.title == "Mr" else self.title_mrs_radio
        title_radio.check()
        self.password_input.fill(user.password)
        self.birth_day_select.select_option(user.birth_day)
        self.birth_month_select.select_option(user.birth_month)
        self.birth_year_select.select_option(user.birth_year)
        self.newsletter_checkbox.check()
        self.offers_checkbox.check()
        self.first_name_input.fill(user.first_name)
        self.last_name_input.fill(user.last_name)
        self.company_input.fill(user.company)
        self.address_input.fill(user.address)
        self.address2_input.fill(user.address2)
        self.country_select.select_option(user.country)
        self.state_input.fill(user.state)
        self.city_input.fill(user.city)
        self.zipcode_input.fill(user.zipcode)
        self.mobile_number_input.fill(user.mobile_number)

    def create_account(self) -> None:
        self.logger.info("Submitting account creation")
        self.create_account_button.click()
