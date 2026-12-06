import random
import string
import time

import pytest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import MainPageLocators, RegistrationPageLocators
from urls import BASE_URL, REGISTER_URL
from utils.helpers import login_via_form, safe_click


def generate_name():
    """Генерирует имя пользователя."""
    return "Оксана"


def generate_email():
    """Генерирует уникальный email: к цифрам добавляем метку времени,
    иначе 1000 комбинаций заканчиваются и регистрация молча падает."""
    name = "oksana"
    surname = "pereeva"
    cohort = "59"
    digits = "".join(random.choices(string.digits, k=3))
    stamp = time.strftime("%d%H%M%S")
    return f"{name}_{surname}_{cohort}_{digits}{stamp}@yandex.ru"


def generate_password(length=7):
    """Генерирует случайный пароль из букв и цифр."""
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choices(alphabet, k=length))


def register_user(driver, name, email, password, timeout=20):
    """Регистрирует пользователя через UI.

    Возвращает True только при реальном переходе на страницу входа:
    на странице регистрации тоже есть input с email, поэтому проверка
    «поле видно» молча пропускала неудачную регистрацию.
    """
    driver.get(REGISTER_URL)
    wait = WebDriverWait(driver, timeout)
    wait.until(EC.visibility_of_element_located(RegistrationPageLocators.NAME_FIELD))

    name_field = wait.until(
        EC.element_to_be_clickable(RegistrationPageLocators.NAME_FIELD)
    )
    name_field.click()
    name_field.send_keys(name)

    email_field = wait.until(
        EC.element_to_be_clickable(RegistrationPageLocators.EMAIL_FIELD)
    )
    email_field.click()
    email_field.send_keys(email)

    password_field = wait.until(
        EC.element_to_be_clickable(RegistrationPageLocators.PASSWORD_FIELD)
    )
    password_field.click()
    password_field.send_keys(password)

    safe_click(driver, RegistrationPageLocators.SUBMIT_BUTTON)

    try:
        WebDriverWait(driver, timeout).until(EC.url_contains("/login"))
        return True
    except TimeoutException:
        return False


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def registered_user():
    """Создаёт ОДНОГО тестового пользователя на весь прогон.

    Регистрация выполняется в отдельном временном браузере, который
    закрывается сразу после создания пользователя. Так база не засоряется:
    вместо 13 новых аккаунтов за прогон создаётся ровно один.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        name = generate_name()
        email = generate_email()
        password = generate_password()

        for attempt in range(3):
            try:
                if register_user(driver, name, email, password):
                    break
            except Exception:
                pass
        else:
            raise RuntimeError(
                "Не удалось зарегистрировать тестового пользователя за 3 попытки"
            )

        return {"name": name, "email": email, "password": password}
    finally:
        driver.quit()


@pytest.fixture
def new_user(registered_user):
    """Возвращает данные тестового пользователя (создаётся один раз на прогон)."""
    return registered_user


@pytest.fixture
def logged_in_user(driver, new_user):
    """Предусловие для тестов переходов и выхода: пользователь зарегистрирован
    и вошёл в аккаунт. Использовать в тестах вместо повторения шагов входа."""
    driver.get(BASE_URL)
    safe_click(driver, MainPageLocators.LOGIN_BUTTON_MAIN)
    login_via_form(driver, new_user)
    return new_user


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Сохраняет скриншот при падении теста."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            try:
                driver.save_screenshot(f"fail_{item.name}.png")
            except Exception:
                pass
