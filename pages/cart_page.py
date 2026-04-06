from pages.base_page import BasePage

class CartPage(BasePage):
    # Виджет корзины
    CART_WIDGET = "#cartWidget"
    # Элемент товара в корзине
    CART_ITEM = "#cartWidget .list-group-item"
    # Название товара
    CART_ITEM_NAME = "#cartWidget .list-group-item a.font-weight-bold"
    # Цена товара
    CART_ITEM_PRICE = "#cartWidget .list-group-item .col-md-2:nth-child(2)"

    def is_product_in_cart(self, product_name: str) -> bool:
        """Проверяет, есть ли товар в корзине по части названия."""
        locator = self.page.locator(
            f"xpath=//*[@id='cartWidget']//a[contains(@class,'font-weight-bold')"
            f" and contains(., '{product_name}')]"
        )
        try:
            locator.first.wait_for(timeout=10000)
            return True
        except Exception:
            return False

    def get_product_price_in_cart(self, product_name: str) -> str:
        """Возвращает цену товара в корзине в виде строки."""
        locator = self.page.locator(
            f"xpath=//*[@id='cartWidget']//div[contains(@class,'list-group-item')]"
            f"[.//a[contains(., '{product_name}')]]"
            f"//div[contains(@class,'col-md-2')][1]"
        )
        try:
            locator.first.wait_for(timeout=10000)
            return locator.first.text_content().strip()
        except Exception:
            return ""