from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import BASE_URL, generate_email, generate_name
from locators import LoginPageLocators, RegistrationPageLocators


class TestRegistration:
    def test_successful_registration(self, new_user):
        """Успешная регистрация: после заполнения формы попадаем на страницу входа."""
        driver = new_user["driver"]
        wait = WebDriverWait(driver, 10)

        title_login = wait.until(EC.visibility_of_element_located(LoginPageLocators.TITLE_LOGIN))
        assert title_login.is_displayed(), "После регистрации не открылась страница входа"
        assert driver.current_url.endswith("/login"), (
            f"Ожидалась страница входа, открылся {driver.current_url}"
        )

    def test_registration_fails_with_short_password(self, driver):
        """Ошибка «Некорректный пароль» при пароле короче 6 символов."""
        driver.get(BASE_URL + "register")
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(RegistrationPageLocators.NAME_FIELD))
        driver.find_element(*RegistrationPageLocators.NAME_FIELD).send_keys(generate_name())
        driver.find_element(*RegistrationPageLocators.EMAIL_FIELD).send_keys(generate_email())
        driver.find_element(*RegistrationPageLocators.PASSWORD_FIELD).send_keys("12345")
        driver.find_element(*RegistrationPageLocators.SUBMIT_BUTTON).click()

        error = wait.until(
            EC.visibility_of_element_located(RegistrationPageLocators.PASSWORD_ERROR))
        assert "Некорректный пароль" in error.text
