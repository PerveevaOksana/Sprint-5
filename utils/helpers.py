from selenium.common.exceptions import TimeoutException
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


def login_via_form(driver, user, timeout=30):
    """Заполняет форму входа, нажимает «Войти» и возвращает кнопку
    «Оформить заказ» — по ней тест делает assert."""
    # Если уже залогинены — сразу возвращаем найденную кнопку
    try:
        WebDriverWait(driver, 3).until(
            EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON)
        )
        return driver.find_element(*MainPageLocators.ORDER_BUTTON)
    except TimeoutException:
        pass

    wait = WebDriverWait(driver, timeout)
    wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_FIELD))
    driver.find_element(*LoginPageLocators.EMAIL_FIELD).send_keys(user["email"])
    driver.find_element(*LoginPageLocators.PASSWORD_FIELD).send_keys(user["password"])

    # Кликаем через JS — исключаем перехват клика перекрывающими слоями
    submit = driver.find_element(*LoginPageLocators.SUBMIT_BUTTON)
    driver.execute_script("arguments[0].click();", submit)

    return wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_BUTTON))
