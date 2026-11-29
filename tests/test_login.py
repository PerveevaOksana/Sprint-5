from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import BASE_URL
from locators import (
    LoginPageLocators,
    MainPageLocators,
    RecoveryPageLocators,
    RegistrationPageLocators,
)
from tests.helpers import login_via_form


class TestLogin:
    def test_login_by_main_button(self, driver, new_user):
        """Вход через кнопку «Войти в аккаунт» на главной странице."""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON_MAIN))

        # Кликаем через JavaScript — подложка модального окна не перехватит клик
        login_button = driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN)
        driver.execute_script("arguments[0].click();", login_button)

        login_via_form(driver, new_user)

    def test_login_by_personal_cabinet_button(self, driver, new_user):
        """Вход через кнопку «Личный Кабинет» в шапке."""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))

        # Кликаем через JavaScript — этот клик не блокируется перекрывающими элементами
        cabinet_button = driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        driver.execute_script("arguments[0].click();", cabinet_button)

        login_via_form(driver, new_user)

    def test_login_from_registration_page(self, driver, new_user):
        """Вход через кнопку «Войти» на странице регистрации."""
        driver.get(BASE_URL + "register")
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(RegistrationPageLocators.LOGIN_LINK))
        driver.find_element(*RegistrationPageLocators.LOGIN_LINK).click()
        login_via_form(driver, new_user)

    def test_login_after_password_recovery(self, driver, new_user):
        """Вход через кнопку «Войти» на странице восстановления пароля."""
        driver.get(BASE_URL + "login")
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(LoginPageLocators.RECOVER_LINK))
        driver.find_element(*LoginPageLocators.RECOVER_LINK).click()

        wait.until(EC.visibility_of_element_located(RecoveryPageLocators.LOGIN_LINK))
        driver.find_element(*RecoveryPageLocators.LOGIN_LINK).click()
        login_via_form(driver, new_user)
