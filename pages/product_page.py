from pages.base_page import BasePage
import allure
import re

class ProductPage(BasePage):
    PRODUCT_TITLE = "h1"
    CHARACTERISTICS_TAB = "#singleProdParamTab"
    CHARACTERISTICS_PANEL = "#singleProdParam"
    CHARACTERISTICS_ROWS = "#singleProdParam table tbody tr"
    PRODUCT_PRICE = ".product-price__now_price b"

    def get_product_name(self) -> str:
        return self.page.locator(self.PRODUCT_TITLE).first.text_content().strip()

    def get_product_price(self) -> str:
        price_text = self.page.locator(self.PRODUCT_PRICE).first.text_content()
        return re.sub(r'[^\d]', '', price_text)

    def open_characteristics_tab(self):
        with allure.step("Открыть вкладку 'Характеристики'"):
            tab = self.page.locator(self.CHARACTERISTICS_TAB)
            tab.wait_for(timeout=10000)
            self.scroll_to_element(tab)
            tab.click()
            self.page.locator(self.CHARACTERISTICS_PANEL).wait_for(state="visible")

    def get_width(self) -> str:
        rows = self.page.locator(self.CHARACTERISTICS_ROWS).all()
        for row in rows:
            cells = row.locator("td").all()
            if len(cells) >= 2 and "ширина" in cells[0].text_content().lower():
                return cells[1].text_content().strip()
        return ""