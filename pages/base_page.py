"""Base class for all page objects.

Page objects expose *behaviors* (login, add_to_cart, ...) and *locators*.
Assertions live in tests via ``playwright.sync_api.expect`` — keeping the
page layer assertion-free makes it reusable across positive/negative tests.
"""

import logging

from playwright.sync_api import Page


class BasePage:
    #: Path relative to base_url; override in subclasses.
    url_path: str = "/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.logger = logging.getLogger(self.__class__.__name__)

    def open(self):
        """Navigate to this page's URL (resolved against the context base_url)."""
        self.logger.info("Opening page: %s", self.url_path)
        self.page.goto(self.url_path)
        return self

    def reload(self):
        self.logger.info("Reloading page")
        self.page.reload()
        return self
