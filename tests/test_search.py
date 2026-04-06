import pytest
import allure
from pages.base_page import BasePage
from pages.search_results_page import SearchResultsPage
from config.settings import BASE_URL

@allure.feature("Поиск")
@allure.story("Поиск по названию")
def test_search_by_name(page):
    base_page = BasePage(page)
    base_page.navigate(BASE_URL)

    SEARCH_INPUT = "//input[@type='search']"
    SEARCH_BUTTON = "//button[@type='submit']"

    search_query = "Лотос"
    page.locator(SEARCH_INPUT).fill(search_query)
    page.locator(SEARCH_BUTTON).click()
    page.wait_for_load_state("networkidle")

    search_results = SearchResultsPage(page)
    search_results.wait_for_selector(search_results.SEARCH_RESULT_ITEMS, timeout=10000)

    first_result_name = search_results.get_first_result_name()
    assert search_query.lower() in first_result_name.lower(), \
        f"Первый результат '{first_result_name}' не содержит '{search_query}'"