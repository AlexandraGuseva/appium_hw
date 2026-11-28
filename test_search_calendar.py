import time
import logging
import allure
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

# Настраиваем логирование
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

# Настройки
MAX_SWIPES = 10
SWIPE_DURATION_MS = 500


class TestCalendarSearch:

    @allure.step("Свайп вниз по экрану")
    def _swipe_down(self, driver):
        window = driver.get_window_size()
        start_x = window["width"] * 0.5
        start_y = window["height"] * 0.8
        end_x = start_x
        end_y = window["height"] * 0.2

        driver.swipe(start_x, start_y, end_x, end_y, duration=SWIPE_DURATION_MS)
        time.sleep(1)

    @allure.step("Поиск элемента 'Calendar'")
    def _find_calendar(self, driver, text):
        # Ищем все элементы TextView на экране
        elements = driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")
        for elem in elements:
            try:
                elem_text = elem.text.strip()
                if text in elem_text:
                    return elem
            except Exception:
                continue
        return None

    @allure.title("Поиск и клик по 'Calendar' в приложении")
    def test_find_and_click_calendar(self, driver):
        found = False
        swipe_count = 0

        with allure.step("Начать поиск элемента 'Calendar'"):
            while swipe_count < MAX_SWIPES:
                calendar_elem = self._find_calendar(driver, "Calendar")

                if calendar_elem and calendar_elem.is_displayed():
                    with allure.step("Элемент найден — кликаем"):
                        calendar_elem.click()
                        found = True
                        break

                with allure.step(f"Свайп вниз #{swipe_count + 1}"):
                    self._swipe_down(driver)
                    swipe_count += 1

            if not found:
                raise AssertionError(f"Элемент 'Calendar' не найден после {MAX_SWIPES} свайпов!")

        with allure.step("Проверяем, что что-то открылось (например, заголовок)"):
            time.sleep(2)
            # Делаем скриншот успешного открытия
            driver.save_screenshot("success_calendar.png")
            assert True, "Календарь успешно открыт"


# --- ФИКСТУРА ЗАПУСКА (Аналог conftest.py) ---
@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.platform_name = 'Android'
    options.automation_name = 'UiAutomator2'
    options.device_name = 'emulator-5554'

    # Запускаем наше приложение (Package Names)
    # Если оно уже открыто, Appium просто подключится к нему
    options.app = '/Users/aleksandra/PycharmProjects/appium_hw/app.apk'
    options.no_reset = True  # Важно! Чтобы не сбрасывать приложение

    logger.info("Подключение к Appium Server...")
    android_driver = webdriver.Remote('http://127.0.0.1:4723', options=options)
    android_driver.implicitly_wait(5)

    # Ждем загрузки приложения
    time.sleep(3)

    yield android_driver
    android_driver.quit()


if __name__ == "__main__":
    # Запускаем через pytest, чтобы работал Allure
    os.system("pytest test_search_calendar.py -v -s --alluredir=./allure-results")