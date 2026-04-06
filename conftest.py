# conftest.py
import pytest
import allure
from allure_commons.types import AttachmentType

# Убираем фикстуру browser_context_args полностью
# playwright предоставляет свои настройки по умолчанию

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Делает скриншот при падении теста"""
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        if "page" in item.fixturenames:
            page = item.funcargs["page"]
            screenshot = page.screenshot()
            allure.attach(screenshot, name="screenshot_on_failure",
                          attachment_type=AttachmentType.PNG)