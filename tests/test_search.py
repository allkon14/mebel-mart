import pytest
import allure
from pages.base_page import BasePage
from pages.search_results_page import SearchResultsPage
from config.settings import BASE_URL

@allure.feature("Поиск")
@allure.story("Поиск товара по названию (Бостон)")
def test_search_by_name(page):
    base_page = BasePage(page)
    base_page.navigate(BASE_URL)

    SEARCH_INPUT = ".searchInput"
    SEARCH_BUTTON = "button.submit"
    search_query = "Бостон"

    page.fill(SEARCH_INPUT, search_query)
    page.click(SEARCH_BUTTON)
    page.wait_for_load_state("networkidle")

    search_results = SearchResultsPage(page)
    first_result_name = search_results.get_first_product_name()
    assert search_query.lower() in first_result_name.lower()