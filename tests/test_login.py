from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from urls import BASE_URL
from locators import (
    LoginPageLocators,
    MainPageLocators,
    RecoveryPageLocators,
    RegistrationPageLocators,
)
from utils.helpers import login_via_form, js_click


class TestLogin:
    def test_login_by_main_button(self, driver, new_user):
        """Вход через кнопку «Войти в аккаунт» на главной странице."""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON_MAIN))

        # Кликаем через JavaScript — подложка модального окна не перехватит клик
        js_click(driver, MainPageLocators.LOGIN_BUTTON_MAIN)

        login_via_form(driver, new_user)

        # Вход удался, если на главной видна кнопка «Оформить заказ»
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    def test_login_by_personal_cabinet_button(self, driver, new_user):
        """Вход через кнопку «Личный Кабинет» в шапке."""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))

        # Этот клик не блокируется перекрывающими элементами
        js_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

        login_via_form(driver, new_user)

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    def test_login_from_registration_page(self, driver, new_user):
        """Вход через кнопку «Войти» на странице регистрации."""
        driver.get(BASE_URL + "register")
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(RegistrationPageLocators.LOGIN_LINK))

        js_click(driver, RegistrationPageLocators.LOGIN_LINK)

        login_via_form(driver, new_user)

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    def test_login_after_password_recovery(self, driver, new_user):
        """Вход через кнопку «Войти» на странице восстановления пароля."""
        driver.get(BASE_URL + "login")
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(LoginPageLocators.RECOVER_LINK))

        js_click(driver, LoginPageLocators.RECOVER_LINK)

        wait.until(EC.visibility_of_element_located(RecoveryPageLocators.LOGIN_LINK))

        # И ссылку «Войти» на странице восстановления кликаем так же
        js_click(driver, RecoveryPageLocators.LOGIN_LINK)

        login_via_form(driver, new_user)

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()
