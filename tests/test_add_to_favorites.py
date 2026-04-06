import pytest
import allure
from pages.catalog_page import CatalogPage
from pages.favorites_page import FavoritesPage
from config.settings import CATALOG_URL

@allure.feature("Избранное")
@allure.story("Добавление в избранное")
def test_add_to_favorites(page):
    catalog_page = CatalogPage(page)
    catalog_page.navigate(CATALOG_URL)
    catalog_page.wait_for_selector(catalog_page.PRODUCT_ITEMS)

    first_product_name = catalog_page.get_first_product_name()
    catalog_page.add_first_to_favorites()

    page.wait_for_timeout(1000)

    catalog_page.go_to_favorites()
    page.wait_for_load_state("networkidle")

    favorites_page = FavoritesPage(page)
    favorites_page.wait_for_selector(favorites_page.FAVORITE_ITEMS, timeout=10000)

    assert favorites_page.is_product_in_favorites(first_product_name), \
        f"Товар {first_product_name} не найден в избранном"