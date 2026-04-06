import pytest
import allure
import re
from pages.catalog_page import CatalogPage
from pages.cart_page import CartPage
from config.settings import CATALOG_URL

@allure.feature("Корзина")
@allure.story("Добавление товара и проверка стоимости")
def test_add_to_cart(page):
    catalog_page = CatalogPage(page)
    catalog_page.navigate(CATALOG_URL)
    catalog_page.wait_for_selector(catalog_page.PRODUCT_ITEMS)

    first_product_name = catalog_page.get_first_product_name()
    first_product_price = catalog_page.get_first_product_price()

    catalog_page.add_first_to_cart()
    page.wait_for_timeout(1000)
    catalog_page.go_to_cart()
    page.wait_for_load_state("networkidle")

    cart_page = CartPage(page)
    cart_page.wait_for_selector(cart_page.CART_ITEMS, timeout=10000)

    assert cart_page.is_product_in_cart(first_product_name), \
        f"Товар {first_product_name} не найден в корзине"

    price_in_cart = cart_page.get_product_price_in_cart(first_product_name)
    price_catalog_num = int(re.sub(r'[^\d]', '', first_product_price))
    price_cart_num = int(re.sub(r'[^\d]', '', price_in_cart))
    assert price_catalog_num == price_cart_num, \
        f"Цена {price_catalog_num} != {price_cart_num}"