import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from urls import BASE_URL
from locators import MainPageLocators, ProfilePageLocators
from utils.helpers import js_click


class TestNavigation:
    def test_go_to_personal_cabinet(self, driver, logged_in_user):
        """Переход в личный кабинет по клику на «Личный Кабинет»."""
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

        # Мы в кабинете, если видна кнопка «Выход»
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
        assert driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).is_displayed()

    def test_go_to_constructor_by_button(self, driver, logged_in_user):
        """Переход из личного кабинета в конструктор по кнопке «Конструктор»."""
        wait = WebDriverWait(driver, 10)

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

    def test_go_to_constructor_by_logo(self, driver, logged_in_user):
        """Переход из личного кабинета в конструктор по логотипу Stellar Burgers."""
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        js_click(driver, MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        wait.until(EC.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))

        # Логотип — svg-иконка в шапке, кликаем через JS
        js_click(driver, MainPageLocators.LOGO_BUTTON)

        wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
        assert driver.find_element(*MainPageLocators.ORDER_BUTTON).is_displayed()

    @pytest.mark.parametrize(
        "start_name, start_locator, section_name, section_locator",
        [
            # из «Соусов» переходим к «Булкам»
            ("Соусы", MainPageLocators.TAB_SAUCES, "Булки", MainPageLocators.TAB_BUNS),
            # из «Булок» (вкладка по умолчанию) — к «Соусам»
            ("Булки", MainPageLocators.TAB_BUNS, "Соусы", MainPageLocators.TAB_SAUCES),
            # из «Соусов» — к «Начинкам»
            ("Соусы", MainPageLocators.TAB_SAUCES, "Начинки", MainPageLocators.TAB_FILLINGS),
        ],
        ids=["Булки", "Соусы", "Начинки"],
    )
    def test_constructor_sections(self, driver, start_name, start_locator, section_name, section_locator):
        """Работают переходы к разделам конструктора: вкладка становится активной."""
        driver.get(BASE_URL)
        wait = WebDriverWait(driver, 10)

        # Для каждого случая сначала уходим на «стартовую» вкладку
        wait.until(EC.visibility_of_element_located(start_locator))
        js_click(driver, start_locator)
        wait.until(EC.visibility_of_element_located(MainPageLocators.active_tab(start_name)))

        # Затем кликаем по целевой вкладке и проверяем, что она активна
        wait.until(EC.visibility_of_element_located(section_locator))
        js_click(driver, section_locator)

        active_element = wait.until(
            EC.visibility_of_element_located(MainPageLocators.active_tab(section_name))
        )
        assert active_element.is_displayed()
