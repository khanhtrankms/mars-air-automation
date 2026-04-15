from __future__ import annotations

from playwright.sync_api import Page

from .base_page import BasePage


class SearchResults(BasePage):
    """Page object for the Mars Air search results page."""

    results_section = "#content"
    page_heading = "#content h2"
    seats_message = "#content p:nth-of-type(1)"
    call_message = "#content p:nth-of-type(2)"
    back_link = "#content a[href^='javascript:window.history.go']"

    def __init__(self, page: Page, base_url: str | None = None) -> None:
        super().__init__(page=page, base_url=base_url)

    def verify_results_heading(self, expected_text: str = "Search Results", exact: bool = True, timeout: int = 10_000) -> bool:
        return self.verify_text(self.page_heading, expected_text, exact=exact, timeout=timeout)

    def verify_seats_available(self, expected_text: str = "Seats available!", exact: bool = True, timeout: int = 10_000) -> bool:
        return self.verify_text(self.seats_message, expected_text, exact=exact, timeout=timeout)

    def verify_call_message(self, expected_text: str = "Call now on 0800 MARSAIR to book!", exact: bool = True, timeout: int = 10_000) -> bool:
        return self.verify_text(self.call_message, expected_text, exact=exact, timeout=timeout)
    
    def verify_promo_code_message(self, expected_text: str, exact: bool = True, timeout: int = 10_000) -> bool:
        promo_code_message_locator = f"{self.results_section} p.promo_code"
        return self.verify_text(promo_code_message_locator, expected_text, exact=exact, timeout=timeout)

    def click_back(self, timeout: int = 10_000) -> None:
        self.logger.info("Clicking the Back link on search results page")
        self.click(self.back_link, timeout=timeout)
