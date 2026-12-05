import pytest
import os
from appium import webdriver
from appium.options.android import UiAutomator2Options


@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.platform_name = 'Android'
    options.automation_name = 'UiAutomator2'
    options.device_name = 'emulator-5554'

    # Относительный путь к APK
    apk_path = os.path.abspath("app.apk")
    options.app = apk_path
    options.no_reset = True

    options.set_capability("appium:ignoreHiddenApiPolicyError", True)
    options.set_capability("appium:autoGrantPermissions", True)
    options.set_capability("appium:disableWindowAnimation", True)

    android_driver = webdriver.Remote('http://127.0.0.1:4723', options=options)
    android_driver.implicitly_wait(5)

    yield android_driver
    android_driver.quit()