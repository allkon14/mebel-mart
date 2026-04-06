import pytest
import allure
from pages.catalog_page import CatalogPage
from pages.product_page import ProductPage
from config.settings import CATALOG_URL

@allure.feature("Карточка товара")
@allure.story("Проверка деталей")
def test_product_details(page):
    catalog_page = CatalogPage(page)
    catalog_page.navigate(CATALOG_URL)
    catalog_page.wait_for_selector(catalog_page.PRODUCT_CARD)

    product_name = "Лотос"
    catalog_page.click_product_by_name(product_name)
    page.wait_for_load_state("networkidle")

    product_page = ProductPage(page)
    product_page.wait_for_selector(product_page.PRODUCT_TITLE, timeout=10000)

    displayed_name = product_page.get_product_name()
    assert product_name in displayed_name, f"Название {displayed_name} не содержит {product_name}"

    product_page.open_characteristics_tab()
    width = product_page.get_width()
    assert width, "Ширина не найдена в характеристиках"