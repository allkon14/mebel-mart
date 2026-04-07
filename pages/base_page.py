import allure
from playwright.sync_api import Page, expect
from config.settings import *
import threading
from utils import allure_attach
import time

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, url: str):
        with allure.step("Открытие URL: {url}"):
            self.page.goto(url)

    def wait_for_element(self, selector: str, timeout: int = DEFAULT_TIMEOUT):
        with allure.step("Ожидание видимости элемента: {selector}"):
            self.page.wait_for_selector(selector, state="visible", timeout=timeout)

    def click(self, selector: str):
        with allure.step("Клик по элементу: {selector}"):
            self.wait_for_element(selector)
            self.page.click(selector)

    def fill(self, selector: str, text: str):
        with allure.step("Ввод текста '{text}' в поле: {selector}"):

            self.wait_for_element(selector)
            self.page.fill(selector, text)

    def get_text(self, selector: str) -> str:
        with allure.step("Получение текста из элемента: {selector}"):
            self.wait_for_element(selector)
            return self.page.locator(selector).text_content().strip()

    def safe_goto_with_retry(self, url: str, retries: int = 2):
        """Безопасный переход с повторными попытками"""
        for attempt in range(retries):
            try:
                with allure.step(f"Попытка {attempt + 1}: перейти на {url}"):
                    self.page.goto(url, wait_until="domcontentloaded", timeout=DEFAULT_TIMEOUT)
                    self.page.wait_for_timeout(1000)
                    return
            except Exception as e:
                if attempt == retries - 1:
                    raise
                allure.attach(f"Ошибка при переходе: {str(e)}. Повторная попытка...",
                              name=f"Retry {attempt + 1}")
                time.sleep(2)

    def take_screenshot(self, name: str = "Скриншот", force: bool = False):
        """Сделать скриншот и прикрепить к отчету (только если это важно)"""
        if force:
            allure.attach(self.page.screenshot(), name=name,
                          attachment_type=allure.attachment_type.PNG)

    def open(self, url: str = ""):
        with allure.step(f"Открыть страницу {url if url else BASE_URL}"):
            self.page.goto(url if url else BASE_URL)

    def wait_for_selector(self, selector: str, state: str = "visible"):
        """Явное ожидание элемента."""
        self.page.locator(selector).first.wait_for(state=state, timeout=DEFAULT_TIMEOUT)

    def click(self, selector: str, description: str = ""):
        """Клик по элементу с описанием для шага Allure."""
        step_name = f"Кликнуть на элемент {description if description else selector}"
        with allure.step(step_name):
            self.wait_for_selector(selector)
            self.page.locator(selector).first.click()

    def fill(self, selector: str, value: str, description: str = ""):
        """Заполнить поле текстом."""
        step_name = f"Заполнить поле {description if description else selector} значением '{value}'"
        with allure.step(step_name):
            self.wait_for_selector(selector)
            self.page.locator(selector).first.fill(value)

    def get_text(self, selector: str) -> str:
        """Получить текст элемента."""
        self.wait_for_selector(selector)
        return self.page.locator(selector).first.text_content()

    def get_attribute(self, selector: str, attribute: str) -> str:
        """Получить атрибут элемента."""
        self.wait_for_selector(selector)
        return self.page.locator(selector).first.get_attribute(attribute)

    def is_visible(self, selector: str) -> bool:
        """Проверить, виден ли элемент."""
        try:
            self.wait_for_selector(selector)
            return True
        except:
            return False

    def make_screenshot_on_failure(self):
        """Скриншот при падении."""
        allure.attach(self.page.screenshot(), name="Скриншот в момент ошибки", attachment_type=allure.attachment_type.PNG)


    def debug_element(self, selector: str, description: str = ""):
        """Отладочный метод для проверки наличия элемента"""
        try:
            element = self.page.locator(selector).first
            is_visible = element.is_visible()
            is_enabled = element.is_enabled()
            text = element.text_content()

            debug_info = f"""
            Элемент: {description or selector}
            Видим: {is_visible}
            Доступен: {is_enabled}
            Текст: {text}
            HTML: {element.inner_html() if is_visible else 'Недоступен'}
            """

            allure.attach(debug_info, name=f"Отладка: {description or selector}")
            return is_visible
        except Exception as e:
            allure.attach(f"Ошибка при проверке элемента: {str(e)}",
                          name=f"Ошибка: {description or selector}")
            return False

    def wait_and_click(self, selector: str, description: str = "", timeout: int = DEFAULT_TIMEOUT):
        """Более надежный клик с ожиданием"""
        with allure.step(f"Кликнуть на элемент {description if description else selector}"):
            try:
                element = self.page.locator(selector).first
                element.wait_for(state="visible", timeout=timeout)
                element.wait_for(state="attached", timeout=timeout)
                element.scroll_into_view_if_needed()
                element.click()
            except Exception as e:
                allure.attach(f"Ошибка клика: {str(e)}\nURL: {self.page.url}",
                              name="Ошибка клика")
                raise

    def safe_goto(self, url: str, wait_until: str = "domcontentloaded", timeout: int = DEFAULT_TIMEOUT):
        """
        Безопасный переход по URL с возможностью выбора состояния загрузки.
        По умолчанию ждет только загрузки DOM, не networkidle.
        """
        with allure.step(f"Перейти на страницу {url}"):
            try:
                self.page.goto(url, wait_until=wait_until, timeout=timeout)
                self.page.wait_for_timeout(1000)
            except Exception as e:
                allure.attach(f"Ошибка при переходе на {url}: {str(e)}", name="Ошибка навигации")
                self.page.goto(url, wait_until="commit", timeout=timeout)
                self.page.wait_for_timeout(2000)