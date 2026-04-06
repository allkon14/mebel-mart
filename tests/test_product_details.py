import pytest
import allure
import re
from pages.catalog_page import CatalogPage
from pages.product_page import ProductPage
from config.settings import CATALOG_URL

@allure.feature("Карточка товара")
@allure.story("Проверка деталей (Бостон)")
def test_product_details(page):
    catalog_page = CatalogPage(page)
    catalog_page.navigate(CATALOG_URL)

    product_name = "Бостон"
    catalog_price_str = catalog_page.get_product_price_by_name(product_name)
    catalog_price = int(re.sub(r'[^\d]', '', catalog_price_str))

    catalog_page.click_product_by_name(product_name)
    page.wait_for_load_state("networkidle")

    product_page = ProductPage(page)
    displayed_name = product_page.get_product_name()
    assert product_name in displayed_name

    product_price = int(product_page.get_product_price())
    assert catalog_price == product_price, "Цена в каталоге не совпадает с ценой в карточке"

    product_page.open_characteristics_tab()
    assert product_page.get_width(), "Ширина не найдена в характеристиках"