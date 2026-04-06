from pages.base_page import BasePage

class SearchResultsPage(BasePage):
    # Контейнер страницы поиска
    PAGE_CONTAINER = ".page-search"
    # Карточка товара в результатах
    PRODUCT_CARD = ".page-search .product-card"
    # Название товара в результатах
    PRODUCT_NAME = ".page-search .product-card__name a"

    def get_first_product_name(self) -> str:
        """Возвращает название первого товара в результатах поиска."""
        try:
            first_product = self.page.locator(self.PRODUCT_NAME).first
            first_product.wait_for(timeout=10000)
            return first_product.text_content().strip()
        except Exception:
            return ""