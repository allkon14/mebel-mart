from pages.base_page import BasePage
import allure
import re

class CatalogPage(BasePage):
    # ---------- Фильтр ----------
    # Блок фильтра
    FILTER_BLOCK = "#filterContainer"
    # Заголовок фильтра
    PRICE_FILTER_TITLE = "xpath=//a[text()='Цена']"
    # Поле слайдера
    PRICE_SLIDER_INPUT = "#w0"
    PRICE_SLIDER_ELEMENT = "#w0-slider"
    # Кнопка "Применить фильтр"
    APPLY_BUTTON = "xpath=//div[contains(text(), 'Применить фильтр')]"

    # ---------- Карточки товаров ----------
    # Общий контейнер для карточек
    PRODUCT_CARD = ".product-card"
    # Название товара
    PRODUCT_NAME_LINK = ".product-card__name a"
    # Кнопка покупки
    PRODUCT_BUY_BTN = ".product-card .btn.btn-primary.btn-block"
    # XPath для текущей цены со скидкой
    PRODUCT_CURRENT_PRICE_XPATH = (
        "//div[contains(@class,'product-card__now_price')]"
        "//b[not(ancestor::div[contains(@class,'product-card__old_price')])"
        " and normalize-space(.)!='' and normalize-space(.)!='₽']"
    )
    FAVORITE_BUTTON = ".favorite-icon"

    # ---------- Иконки в шапке ----------
    CART_ICON = ".header-laptop__cart a"
    # Иконка избранного в хедере
    FAVORITE_ICON = "a[href='/favorite/']"

    def open_price_filter(self):
        """Раскрывает блок фильтра по цене."""
        with allure.step("Раскрыть фильтр по цене"):
            # Проверяем, видим ли уже слайдер
            if self.page.locator(self.PRICE_SLIDER_INPUT).is_visible():
                return
            # Ищем заголовок фильтра и кликаем
            title = self.page.locator(self.PRICE_FILTER_TITLE)
            self.scroll_to_element(title)
            title.click()
            # Ждём появления слайдера
            self.page.wait_for_selector(self.PRICE_SLIDER_ELEMENT, timeout=10000)

    def set_price_range(self, price_from: int, price_to: int):
        """
        Устанавливает цену через JavaScript API слайдера.
        """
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
            self.page.locator(self.APPLY_BUTTON).scroll_into_view_if_needed()
            self.page.locator(self.APPLY_BUTTON).click()
            self.page.wait_for_load_state("networkidle")

    def get_all_products(self):
        """Возвращает список всех карточек товаров."""
        self.wait_for_selector(self.PRODUCT_CARD, timeout=15000)
        return self.page.locator(self.PRODUCT_CARD).all()

    def get_first_product_name(self) -> str:
        """Возвращает название первого товара в списке."""
        products = self.get_all_products()
        if not products:
            return ""
        name = products[0].locator(self.PRODUCT_NAME_LINK)
        return name.inner_text().strip() if name.count() > 0 else ""

    def get_first_product_price(self) -> str:
        """Возвращает цену первого товара в виде строки."""
        products = self.get_all_products()
        if not products:
            return "0"
        price = products[0].locator(self.PRODUCT_CURRENT_PRICE_XPATH)
        if price.count() == 0:
            return "0"
        return price.inner_text()

    def get_product_price(self, product) -> int:
        """Извлекает цену из объекта карточки и возвращает число."""
        price = product.locator(self.PRODUCT_CURRENT_PRICE_XPATH)
        if price.count() == 0:
            return 0
        price_text = price.inner_text()
        return int(re.sub(r'[^\d]', '', price_text))

    def click_product_by_name(self, product_name: str):
        """Находит и кликает по карточке товара по названию."""
        with allure.step(f"Клик по товару {product_name}"):
            product_card = self.page.locator(self.PRODUCT_CARD).filter(has_text=product_name).first
            product_card.locator(self.PRODUCT_NAME_LINK).click()

    def add_first_to_favorites(self):
        """Добавляет первый товар в избранное."""
        with allure.step("Добавить первый товар в избранное"):
            products = self.get_all_products()
            if products:
                fav_button = products[0].locator(self.FAVORITE_BUTTON)
                if fav_button.count() > 0:
                    fav_button.first.click()

    def add_first_to_cart(self):
        """Добавляет первый товар в корзину."""
        with allure.step("Добавить первый товар в корзину"):
            products = self.get_all_products()
            if products:
                cart_button = products[0].locator(self.PRODUCT_BUY_BTN)
                if cart_button.count() > 0:
                    cart_button.first.click()

    def go_to_cart(self):
        """Переходит в корзину по иконке в хедере."""
        with allure.step("Перейти в корзину"):
            self.page.locator(self.CART_ICON).first.click()

    def go_to_favorites(self):
        """Переходит в избранное по иконке в хедере."""
        with allure.step("Перейти в избранное"):
            self.page.locator(self.FAVORITE_ICON).first.click()

    def is_favorite_active(self, index: int = 0) -> bool:
        """Проверяет, активна ли иконка избранного у указанного товара."""
        products = self.get_all_products()
        if index >= len(products):
            return False
        active_icon = products[index].locator(f"{self.FAVORITE_BUTTON}.active")
        return active_icon.count() > 0

    def scroll_to_element(self, element):
        """Прокручивает страницу до указанного элемента."""
        element.scroll_into_view_if_needed()