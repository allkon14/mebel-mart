from pages.base_page import BasePage

class FavoritesPage(BasePage):
    # Страница избранного
    PAGE_CONTAINER = ".page-favorite"
    # Карточка товара в избранном
    PRODUCT_CARD = ".page-favorite .product-card"
    # Название товара в избранном
    PRODUCT_NAME_LINK = ".page-favorite .product-card__name a"

    def is_product_in_favorites(self, product_name: str) -> bool:
        """Проверяет, есть ли товар в избранном по названию."""
        locator = self.page.locator(
            f"xpath=//div[contains(@class,'product-card__name')]"
            f"//a[contains(., '{product_name}')]"
        )
        try:
            locator.first.wait_for(timeout=10000)
            return True
        except Exception:
            return False