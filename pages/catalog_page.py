from pages.base_page import BasePage
import allure
import re

class CatalogPage(BasePage):
    FILTER_BLOCK = "#filterContainer"
    PRICE_FILTER_TITLE = "xpath=//a[text()='Цена']"
    PRICE_SLIDER_INPUT = "#w0"
    PRICE_SLIDER_ELEMENT = "#w0-slider"
    APPLY_BUTTON = "xpath=//div[contains(text(), 'Применить фильтр')]"
    PRODUCT_CARD = ".product-card"
    PRODUCT_NAME_LINK = ".product-card__name a"
    PRODUCT_BUY_BTN = ".product-card .btn.btn-primary.btn-block"
    PRODUCT_CURRENT_PRICE_XPATH = (
        "//div[contains(@class,'product-card__now_price')]"
        "//b[not(ancestor::div[contains(@class,'product-card__old_price')])"
        " and normalize-space(.)!='' and normalize-space(.)!='₽']"
    )
    FAVORITE_BUTTON = ".favorite-icon"
    CART_ICON = ".header-laptop__cart a"
    FAVORITE_ICON = "a[href='/favorite/']"

    def open_price_filter(self):
        with allure.step("Раскрыть фильтр по цене"):
            if self.page.locator(self.PRICE_SLIDER_INPUT).is_visible():
                return
            title = self.page.locator(self.PRICE_FILTER_TITLE)
            self.scroll_to_element(title)
            title.click()
            self.page.wait_for_selector(self.PRICE_SLIDER_ELEMENT, timeout=10000)

    def set_price_range(self, price_from: int, price_to: int):
        with allure.step(f"Установка цены от {price_from} до {price_to}"):
            self.page.evaluate(
                """
                ([min, max]) => {
                    var el = document.querySelector('#w0');
                    el.value = min + ',' + max;
                    el.setAttribute('value', min + ',' + max);
                    if (typeof $ !== 'undefined' && $(el).data('slider')) {
                        $(el).slider('setValue', [min, max]);
                        $(el).trigger({type: 'slideStop', value: [min, max]});
                        $(el).trigger({type: 'change', value: [min, max]});
                    }
                }
                """,
                [price_from, price_to],
            )
            self.page.wait_for_timeout(2000)

    def apply_filter(self):
        with allure.step("Применить фильтр"):
            btn = self.page.locator(self.APPLY_BUTTON)
            btn.scroll_into_view_if_needed()
            btn.click()
            self.page.wait_for_load_state("networkidle")

    def get_all_products(self):
        self.wait_for_selector(self.PRODUCT_CARD, timeout=15000)
        return self.page.locator(self.PRODUCT_CARD).all()

    def get_first_product_name(self) -> str:
        products = self.get_all_products()
        if not products: return ""
        return products[0].locator(self.PRODUCT_NAME_LINK).inner_text().strip()

    def get_first_product_price(self) -> str:
        products = self.get_all_products()
        if not products: return "0"
        return products[0].locator(self.PRODUCT_CURRENT_PRICE_XPATH).first.inner_text().strip()

    def get_product_price(self, product) -> int:
        price_loc = product.locator(self.PRODUCT_CURRENT_PRICE_XPATH)
        if price_loc.count() == 0: return 0
        return int(re.sub(r'[^\d]', '', price_loc.first.inner_text()))

    def click_product_by_name(self, product_name: str):
        with allure.step(f"Клик по товару {product_name}"):
            product = self.page.locator(self.PRODUCT_CARD).filter(has_text=product_name).first
            product.locator(self.PRODUCT_NAME_LINK).click()

    def get_product_price_by_name(self, product_name: str) -> str:
        product = self.page.locator(self.PRODUCT_CARD).filter(has_text=product_name).first
        return product.locator(self.PRODUCT_CURRENT_PRICE_XPATH).first.inner_text().strip()

    def add_first_to_favorites(self):
        with allure.step("Добавить первый товар в избранное"):
            products = self.get_all_products()
            if products:
                products[0].locator(self.FAVORITE_BUTTON).first.click()

    def add_first_to_cart(self):
        with allure.step("Добавить первый товар в корзину"):
            products = self.get_all_products()
            if products:
                products[0].locator(self.PRODUCT_BUY_BTN).first.click()

    def is_favorite_active(self, index: int = 0) -> bool:
        products = self.get_all_products()
        if index >= len(products): return False
        return "active" in products[index].locator(self.FAVORITE_BUTTON).first.get_attribute("class")

    def go_to_cart(self):
        with allure.step("Перейти в корзину"):
            self.page.locator(self.CART_ICON).first.click()

    def go_to_favorites(self):
        with allure.step("Перейти в избранное"):
            self.page.locator(self.FAVORITE_ICON).first.click()