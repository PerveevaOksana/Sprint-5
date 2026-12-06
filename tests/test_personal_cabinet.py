from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import MainPageLocators, ProfilePageLocators, LoginPageLocators


class TestPersonalCabinet:
    def test_logout_from_profile(self, driver, logged_in_user):
        """
        Предусловие (регистрация и вход) выполняет фикстура logged_in_user.

        1. Открываем личный кабинет.
        2. Проверяем кнопку «Выход».
        3. Нажимаем «Выход» и проверяем возврат на страницу входа.
        """
        wait = WebDriverWait(driver, 10)

        # 1. Открываем личный кабинет
        wait.until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        # 2. Кнопка «Выход» должна быть видна
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
        assert driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).is_displayed(), (
            "В личном кабинете не видна кнопка «Выход»"
        )

        # 3. Выходим из аккаунта
        driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

        # После выхода мы должны оказаться на странице входа
        email_field = wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_FIELD))
        assert email_field.is_displayed(), "После выхода не открылась форма входа"
        assert driver.current_url.endswith("/login"), (
            f"После выхода ожидалась страница входа, открылся {driver.current_url}"
        )
