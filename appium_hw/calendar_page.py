import allure
from appium.webdriver.common.appiumby import AppiumBy
from config import CALENDAR_TEXT, SWIPE_DURATION_MS


class CalendarPage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Выполнить свайп вниз по экрану")
    def swipe_down(self):
        window = self.driver.get_window_size()
        start_x = window["width"] * 0.5
        start_y = window["height"] * 0.75
        end_x = start_x
        end_y = window["height"] * 0.25

        self.driver.swipe(start_x, start_y, end_x, end_y, duration=SWIPE_DURATION_MS)

    @allure.step("Поиск элемента 'Calendar'")
    def find_calendar(self):
        elements = self.driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")
        for elem in elements:
            if CALENDAR_TEXT in elem.text:
                return elem
        return None

    @allure.step("Клик по элементу 'Calendar'")
    def click_calendar(self):
        elem = self.find_calendar()
        if elem:
            elem.click()
            return True
        return False