from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators

BASE_URL = "https://stellarburgers.education-services.ru/"


class TestMainPage:
    def test_main_page_opens(self, driver):
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        # Ждём, пока появится кнопка «Личный Кабинет»
        wait.until(EC.visibility_of_element_located(
            MainPageLocators.PERSONAL_ACCOUNT_BUTTON))

        # Проверяем заголовок страницы
        assert "Stellar Burgers" in driver.title, \
            f"Неверный заголовок: {driver.title}"
