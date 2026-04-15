import pytest

from utils.config import Config
from pages import MarsAirHome, SearchResults

@pytest.mark.smoke
@pytest.mark.search_flow
def test_search_flight_and_verify_results(page):
    home_page = MarsAirHome(page, base_url=Config.BASE_URL)
    home_page.navigate_to()

    home_page.select_departing("July")
    home_page.select_returning("December (two years from now)")
    home_page.submit_search()

    results_page = SearchResults(page, base_url=Config.BASE_URL)
    assert results_page.verify_results_heading(), "Search results heading did not match expected text"
    assert results_page.verify_seats_available(), "Seats available message did not match expected text"
    assert results_page.verify_call_message(), "Call message did not match expected text"
