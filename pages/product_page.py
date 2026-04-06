from pages.base_page import BasePage
import re

class ProductPage(BasePage):
    # Заголовок товара h1
    PRODUCT_TITLE = "h1"
    # Таб "Характеристики"
    CHARACTERISTICS_TAB = "#singleProdParamTab"
    # Панель с характеристиками
    CHARACTERISTICS_PANEL = "#singleProdParam"
    # Строки в таблице характеристик
    CHARACTERISTICS_ROWS = "#singleProdParam table tbody tr"

    def get_product_name(self) -> str:
        """Возвращает название товара из заголовка h1."""
        return self.page.locator(self.PRODUCT_TITLE).first.text_content().strip()

    def open_characteristics_tab(self):
        """Открывает вкладку 'Характеристики'."""
        with allure.step("Открыть вкладку 'Характеристики'"):
            tab = self.page.locator(self.CHARACTERISTICS_TAB)
            tab.wait_for(timeout=10000)
            self.scroll_to_element(tab)
            tab.click()
            self.page.locator(self.CHARACTERISTICS_PANEL).wait_for(state="visible", timeout=10000)
            self.page.wait_for_timeout(2000)

    def get_characteristics(self) -> dict:
        """Парсит таблицу характеристик в словарь."""
        rows = self.page.locator(self.CHARACTERISTICS_ROWS).all()
        characteristics = {}
        for row in rows:
            cells = row.locator("td").all()
            if len(cells) >= 2:
                key = cells[0].text_content().strip()
                value = cells[1].text_content().strip()
                if key:
                    characteristics[key] = value
        return characteristics

    def get_width(self) -> str:
        """
        Возвращает значение ширины из характеристик.
        """
        chars = self.get_characteristics()
        for key, value in chars.items():
            if key.lower().startswith("ширина"):
                return value
        return ""