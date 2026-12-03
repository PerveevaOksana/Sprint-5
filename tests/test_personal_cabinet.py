from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import BASE_URL
from locators import MainPageLocators, ProfilePageLocators, LoginPageLocators
from utils.helpers import login_via_form


class TestPersonalCabinet:
    def test_logout_from_profile(self, driver, new_user):
        """
        1. Входим в аккаунт через хелпер.
        2. Открываем личный кабинет.
        3. Проверяем кнопку «Выход».
        4. Нажимаем «Выход» и проверяем возврат на страницу входа.
        """
        driver.get(BASE_URL + "login")
        wait = WebDriverWait(driver, 10)

        # 1. Входим в аккаунт (одной строкой)
        login_via_form(driver, new_user)

        # 2. Открываем личный кабинет
        wait.until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        # 3. Кнопка «Выход» должна быть видна
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
        assert driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).is_displayed(), (
            "В личном кабинете не видна кнопка «Выход»"
        )

        # 4. Выходим из аккаунта
        driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

        # После выхода мы должны оказаться на странице входа
        email_field = wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_FIELD))
        assert email_field.is_displayed(), "После выхода не открылась форма входа"
        assert driver.current_url.endswith("/login"), (
            f"После выхода ожидалась страница входа, открылся {driver.current_url}"
        )
