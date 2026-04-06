from playwright.sync_api import Page
import allure

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str, timeout: int = 60000):
        with allure.step(f"Переход на страницу {url}"):
            self.page.goto(url)

    def wait_for_selector(self, selector: str, timeout: int = 30000):
        self.page.wait_for_selector(selector, state="visible", timeout=timeout)

    def click(self, selector: str):
        with allure.step(f"Клик по элементу {selector}"):
            self.wait_for_selector(selector)
            self.page.click(selector)

    def fill(self, selector: str, text: str):
        with allure.step(f"Заполнение поля {selector} значением {text}"):
            self.wait_for_selector(selector)
            self.page.fill(selector, text)

    def get_text(self, selector: str) -> str:
        self.wait_for_selector(selector)
        return self.page.locator(selector).text_content().strip()

    # def get_attribute(self, selector: str, attr: str) -> str:
    #     return self.page.get_attribute(selector, attr)
    #
    # def is_visible(self, selector: str) -> bool:
    #     return self.page.is_visible(selector)
    #
    # def take_screenshot(self, name: str = "screenshot"):
    #     screenshot = self.page.screenshot()
    #     allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)
    #
    # def scroll_to_element(self, element):
    #     element.scroll_into_view_if_needed()