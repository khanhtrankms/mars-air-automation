import csv
from pathlib import Path

import pytest

from utils.config import Config
from pages import MarsAirHome, SearchResults

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "promo_code.csv"

def load_promo_codes():
    with DATA_FILE.open(newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        return [row for row in reader]

promo_data = load_promo_codes()

@pytest.mark.parametrize(
    "promo_code,expected_msg",
    [
        (
            row["promo_code"],
            row["expected_msg"].replace("[code]", row["promo_code"]),
        )
        for row in promo_data
    ],
)
@pytest.mark.promo_code
def test_promo_code_and_messages(page, promo_code, expected_msg):
    home_page = MarsAirHome(page, base_url=Config.BASE_URL)
    home_page.navigate_to()

    home_page.select_departing("July")
    home_page.select_returning("December (two years from now)")
    home_page.enter_promotional_code(promo_code)
    home_page.submit_search()

    results_page = SearchResults(page, base_url=Config.BASE_URL)
    assert results_page.verify_promo_code_message(expected_msg), f"Promo code message did not match expected text for promo code '{promo_code}'"

    results_page.click_back()
