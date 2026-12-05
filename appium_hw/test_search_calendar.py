import allure
from calendar_page import CalendarPage
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import CALENDAR_TEXT, CALENDAR_MONTH_TEXT, MAX_SWIPES


@allure.title("Поиск и клик по 'Calendar'")
def test_find_and_click_calendar(driver):
    page = CalendarPage(driver)
    found = False
    swipe_count = 0

    with allure.step(f"Начать поиск элемента '{CALENDAR_TEXT}'"):
        while swipe_count < MAX_SWIPES:
            if page.find_calendar():
                found = page.click_calendar()
                break

            with allure.step(f"Свайп вниз #{swipe_count + 1}"):
                page.swipe_down()
                swipe_count += 1

        if not found:
            raise AssertionError(f"Элемент '{CALENDAR_TEXT}' не найден после {MAX_SWIPES} свайпов.")

    # ЗАМЕЧАНИЕ 1: Реальная проверка результата
    with allure.step("Проверить, что экран календаря открылся"):
        try:
            # Ждем появления текста месяца (проверяем, что открылось приложение)
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR,
                                                f'new UiSelector().textContains("{CALENDAR_MONTH_TEXT}")'))
            )
            # Если текст месяца найден, тест проходит успешно
        except Exception as e:
            allure.attach(driver.get_screenshot_as_png(), name="Ошибка_открытия",
                          attachment_type=allure.attachment_type.PNG)
            raise AssertionError("Экран календаря не открылся или текст месяца не найден") from e