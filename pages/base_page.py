from __future__ import annotations

from urllib.parse import urljoin
from playwright.sync_api import Page, expect

from utils import get_logger

class BasePage:
    """Base page object for common browser actions."""

    def __init__(self, page: Page, base_url: str | None = None) -> None:
        self.page = page
        self.base_url = base_url
        self.logger = get_logger(name=self.__class__.__name__)

    def navigate_to(self, path: str | None = None) -> None:
        """Navigate to a full URL or a path relative to the base URL."""
        if path is None and self.base_url is None:
            raise ValueError("Either base_url or path must be provided to navigate.")

        if path is None:
            url = self.base_url
        elif path.startswith("http://") or path.startswith("https://"):
            url = path
        elif self.base_url is not None:
            url = urljoin(self.base_url.rstrip("/") + "/", path.lstrip("/"))
        else:
            raise ValueError("Relative path provided without a base_url.")

        self.logger.info("Navigating to URL: %s", url)
        self.page.goto(url)

    def click(self, selector: str, timeout: int = 10_000) -> None:
        """Click a web element by selector."""
        self.logger.info("Clicking element: %s", selector)
        self.page.click(selector, timeout=timeout)

    def type_text(
        self,
        selector: str,
        text: str,
        clear: bool = True,
        timeout: int = 10_000,
    ) -> None:
        """Type text into a form field."""
        self.logger.info("Typing text into %s: %s", selector, text)
        if clear:
            self.page.fill(selector, text, timeout=timeout)
        else:
            self.page.type(selector, text, timeout=timeout)

    def verify_text(
        self,
        selector: str,
        expected_text: str,
        exact: bool = True,
        timeout: int = 10_000,
    ) -> bool:
        """Verify that an element contains the expected text."""
        self.logger.info("Verifying text for %s: %s", selector, expected_text)
        locator = self.page.locator(selector)

        try:
            if exact:
                expect(locator).to_have_text(expected_text, timeout=timeout)
            else:
                expect(locator).to_contain_text(expected_text, timeout=timeout)
            self.logger.info("Text verified successfully for %s", selector)
            return True
        except AssertionError as exc:
            actual_text = locator.text_content(timeout=timeout) or ""
            self.logger.warning(
                "Text mismatch for %s: expected=%r actual=%r",
                selector,
                expected_text,
                actual_text.strip(),
            )
            self.logger.debug("Expect assertion: %s", exc)
            return False
