import time

from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementClickInterceptedException,
    StaleElementReferenceException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import MainPageLocators, LoginPageLocators


def js_click(driver, locator, timeout=10):
    """Ждёт элемент и кликает через JavaScript. Работает и для SVG-элементов:
    у них нет метода .click(), поэтому используем dispatchEvent."""
    element = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )
    driver.execute_script(
        """
        var el = arguments[0];
        if (typeof el.click === 'function') {
            el.click();
        } else {
            var evt = document.createEvent('MouseEvent');
            evt.initMouseEvent('click', true, true, window,
                               0, 0, 0, 0, 0, false, false, false, false, 0, null);
            el.dispatchEvent(evt);
        }
        """,
        element,
    )


def safe_click(driver, locator, timeout=15):
    """Кликает по элементу. Если клик перехватил оверлей модалки —
    повторяет попытку, пока не истечёт таймаут."""
    def try_click(d):
        try:
            element = EC.element_to_be_clickable(locator)(d)
        except (NoSuchElementException, StaleElementReferenceException):
            return False
        try:
            element.click()
            return element
        except ElementClickInterceptedException:
            return False

    return WebDriverWait(driver, timeout).until(try_click)


def fill_field(driver, locator, value, timeout=30):
    """Надёжно вводит текст в поле React-формы: выделяет всё содержимое
    (Ctrl+A) и вводит значение поверх. Обычный clear() в React не работает —
    состояние компонента возвращает старый текст, и значения задваиваются."""
    field = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )
    field.click()
    field.send_keys(Keys.CONTROL, "a")
    field.send_keys(value)


def _read_field_value(driver, locator):
    """Возвращает текущее значение поля ввода или заглушку."""
    try:
        return driver.find_element(*locator).get_attribute("value")
    except NoSuchElementException:
        return "<поле не найдено>"


def _collect_error_text(driver):
    """Собирает тексты всех видимых ошибок формы, если они есть."""
    try:
        errors = driver.find_elements(
            By.XPATH, "//*[contains(@class, 'input__error')]"
        )
        return " | ".join(e.text for e in errors if e.text.strip())
    except Exception:
        return ""


def login_via_form(driver, user, timeout=30):
    """Заполняет форму входа, нажимает «Войти» и возвращает кнопку
    «Оформить заказ» — по ней тест делает assert.

    При неудаче повторяет попытку с перезаполнением полей (замена через
    Ctrl+A — безопасно при повторах) и добавляет диагностику в исключение.
    """
    # Если уже залогинены — сразу возвращаем найденную кнопку
    try:
        WebDriverWait(driver, 3).until(
            EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
        )
        return driver.find_element(*MainPageLocators.ORDER_BUTTON)
    except TimeoutException:
        pass

    end_time = time.monotonic() + timeout
    attempt = 0

    while time.monotonic() < end_time:
        attempt += 1

        fill_field(driver, LoginPageLocators.EMAIL_FIELD, user["email"])
        fill_field(driver, LoginPageLocators.PASSWORD_FIELD, user["password"])

        safe_click(driver, LoginPageLocators.SUBMIT_BUTTON)

        # Даём сайту время ответить
        try:
            return WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
            )
        except TimeoutException:
            pass

        if time.monotonic() >= end_time:
            break

    raise TimeoutException(
        "Не удалось войти за {t} сек ({n} попыток). "
        "URL: {url}; email в поле: {email!r}; пароль введён: {pwd!r}; "
        "ошибки формы: {err}".format(
            t=timeout,
            n=attempt,
            url=driver.current_url,
            email=_read_field_value(driver, LoginPageLocators.EMAIL_FIELD),
            pwd=_read_field_value(driver, LoginPageLocators.PASSWORD_FIELD),
            err=_collect_error_text(driver) or "нет",
        )
    )
