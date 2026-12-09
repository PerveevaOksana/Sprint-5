from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import generate_email, generate_name, generate_password, register_user
from locators import LoginPageLocators, RegistrationPageLocators
from test_data import PASSWORD_ERROR_TEXT, SHORT_PASSWORD
from urls import REGISTER_URL


class TestRegistration:
    def test_successful_registration(self, driver):
        """Успешная регистрация: после заполнения формы попадаем на страницу входа.

        Регистрируем отдельного пользователя: здесь регистрация — само
        проверяемое поведение, готовый пользователь из фикстуры не подходит.
        """
        wait = WebDriverWait(driver, 10)

        registered = register_user(
            driver, generate_name(), generate_email(), generate_password()
        )
        assert registered, (
            f"Регистрация не завершилась переходом на страницу входа, "
            f"остались на {driver.current_url}"
        )

        title_login = wait.until(
            EC.visibility_of_element_located(LoginPageLocators.TITLE_LOGIN)
        )
        assert title_login.is_displayed(), "После регистрации не открылась страница входа"
        assert driver.current_url.endswith("/login"), (
            f"Ожидалась страница входа, открылся {driver.current_url}"
        )

    def test_registration_fails_with_short_password(self, driver):
        """Ошибка «Некорректный пароль» при пароле короче 6 символов."""
        driver.get(REGISTER_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(RegistrationPageLocators.NAME_FIELD))
        driver.find_element(*RegistrationPageLocators.NAME_FIELD).send_keys(generate_name())
        driver.find_element(*RegistrationPageLocators.EMAIL_FIELD).send_keys(generate_email())
        driver.find_element(*RegistrationPageLocators.PASSWORD_FIELD).send_keys(SHORT_PASSWORD)
        driver.find_element(*RegistrationPageLocators.SUBMIT_BUTTON).click()

        error = wait.until(
            EC.visibility_of_element_located(RegistrationPageLocators.PASSWORD_ERROR))
        assert PASSWORD_ERROR_TEXT in error.text
