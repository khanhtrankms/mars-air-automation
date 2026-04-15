from __future__ import annotations

from playwright.sync_api import Page

from .base_page import BasePage


class MarsAirHome(BasePage):
    """Page object for the Mars Air home booking form."""

    departing_select = "#departing"
    returning_select = "#returning"
    promotional_code_input = "#promotional_code"
    search_button = "input[type='submit'][value='Search']"
    booking_heading = "form h3"

    def __init__(self, page: Page, base_url: str | None = None) -> None:
        super().__init__(page=page, base_url=base_url)

    def select_departing(self, option_value: str, timeout: int = 10_000) -> None:
        self.logger.info("Selecting departing month: %s", option_value)
        self.page.select_option(self.departing_select, value=option_value, timeout=timeout)

    def select_returning(self, option_value: str, timeout: int = 10_000) -> None:
        self.logger.info("Selecting returning month: %s", option_value)
        self.page.select_option(self.returning_select, value=option_value, timeout=timeout)

    def enter_promotional_code(self, promotional_code: str, timeout: int = 10_000) -> None:
        self.logger.info("Entering promotional code: %s", promotional_code)
        self.type_text(self.promotional_code_input, promotional_code, timeout=timeout)

    def submit_search(self, timeout: int = 10_000) -> None:
        self.logger.info("Submitting search form")
        self.click(self.search_button, timeout=timeout)

    def verify_heading(self, expected_text: str, exact: bool = True, timeout: int = 10_000) -> bool:
        return self.verify_text(self.booking_heading, expected_text, exact=exact, timeout=timeout)
