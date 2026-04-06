import pytest
import allure
from pages.catalog_page import CatalogPage
from config.settings import CATALOG_URL

@allure.feature("Фильтрация")
@allure.story("Фильтр по цене")
def test_filter_by_price(page):
    catalog_page = CatalogPage(page)
    catalog_page.navigate(CATALOG_URL)
    page.wait_for_load_state("networkidle")

    catalog_page.open_price_filter()
    catalog_page.set_price_range(10000, 15000)
    catalog_page.apply_filter()

    page.wait_for_timeout(2000)
    products = catalog_page.get_all_products()
    assert len(products) > 0, "После фильтрации не найдено товаров"

    for product in products:
        price = catalog_page.get_product_price(product)
        assert 10000 <= price <= 15000, f"Цена {price} вне диапазона"