import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import BASE_URL
from locators import MainPageLocators, ProfilePageLocators
from utils.helpers import js_click, login_via_form


class TestNavigation:
    def test_go_to_personal_cabinet(self, driver, new_user):
        """Переход в личный кабинет по клику на «Личный Кабинет»."""
        driver.get(BASE_URL + "login")
        wait = WebDriverWait(driver, 10)

        login_via_form(driver, new_user)

        wait.until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

        # Мы в кабинете, если видна кнопка «Выход»
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
        assert driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).is_displayed()

    def test_go_to_constructor_by_button(self, driver, new_user):
        """Переход из личного кабинета в конструктор по кнопке «Конструктор»."""
        driver.get(BASE_URL + "login")
        wait = WebDriverWait(driver, 10)

        login_via_form(driver, new_user)

        # Открываем личный кабинет
        wait.until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))

        # Возвращаемся в конструктор
        wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_BUTTON))
        js_click(driver, MainPageLocators.CONSTRUCTOR_BUTTON)

        # Признак конструктора — кнопка «Оформить заказ» на главной
        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    def test_go_to_constructor_by_logo(self, driver, new_user):
        """Переход из личного кабинета в конструктор по логотипу Stellar Burgers."""
        driver.get(BASE_URL + "login")
        wait = WebDriverWait(driver, 10)

        login_via_form(driver, new_user)

        wait.until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))

        # Логотип — svg-иконка в шапке, кликаем через JS
        js_click(driver, MainPageLocators.LOGO_BUTTON)

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    @pytest.mark.parametrize(
        "section_name, section_locator, pre_switch",
        [
            # «Булки» активны по умолчанию: сначала уходим на «Начинки»,
            # иначе проверка пройдёт даже без клика по «Булкам»
            ("Булки", MainPageLocators.TAB_BUNS, ("Начинки", MainPageLocators.TAB_FILLINGS)),
            ("Соусы", MainPageLocators.TAB_SAUCES, None),
            ("Начинки", MainPageLocators.TAB_FILLINGS, None),
        ],
    )
    def test_constructor_sections(self, driver, section_name, section_locator, pre_switch):
        """Работают переходы к разделам конструктора: вкладка становится активной."""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        # Для вкладки, активной по умолчанию, сначала переключаемся на другую
        if pre_switch is not None:
            pre_name, pre_locator = pre_switch
            wait.until(EC.visibility_of_element_located(pre_locator))
            js_click(driver, pre_locator)
            pre_active = wait.until(
                EC.visibility_of_element_located(MainPageLocators.active_tab(pre_name))
            )
            assert pre_active.is_displayed()

        wait.until(EC.visibility_of_element_located(section_locator))
        js_click(driver, section_locator)

        active = MainPageLocators.active_tab(section_name)
        # Держим элемент, который вернуло ожидание, — без повторного поиска
        active_element = wait.until(EC.visibility_of_element_located(active))
        assert active_element.is_displayed()
