import random
import string

import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import (
    LoginPageLocators,
    MainPageLocators,
    RegistrationPageLocators,
)

BASE_URL = "https://stellarburgers.education-services.ru/"


def generate_name():
    """Генерирует имя пользователя."""
    return 'Оксана'


def generate_email():
    """Генерирует уникальный email: имя_фамилия_номер_когорты_3 цифры@домен."""
    name = 'oksana'
    surname = 'pereeva'
    cohort = '59'
    digits = ''.join(random.choices(string.digits, k=3))
    return f"{name}_{surname}_{cohort}_{digits}@yandex.ru"


def generate_password(length=7):
    """Генерирует случайный пароль из букв и цифр."""
    alphabet = string.ascii_letters + string.digits
    return ''.join(random.choices(alphabet, k=length))


def login_user(driver, email, password):
    """Заполняет форму входа и нажимает «Войти»."""
    wait = WebDriverWait(driver, 10)
    wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_FIELD))
    driver.find_element(*LoginPageLocators.EMAIL_FIELD).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_FIELD).send_keys(password)
    driver.find_element(*LoginPageLocators.SUBMIT_BUTTON).click()


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    ########time.sleep(5)  # <-- пауза перед закрытием: успеем посмотреть
    driver.quit()


@pytest.fixture
def new_user(driver):
    """Регистрирует нового уникального пользователя и возвращает его данные."""
    name = generate_name()
    email = generate_email()
    password = generate_password()

    driver.get(BASE_URL + "register")
    wait = WebDriverWait(driver, 20)
    wait.until(EC.visibility_of_element_located(RegistrationPageLocators.NAME_FIELD))

    driver.find_element(*RegistrationPageLocators.NAME_FIELD).send_keys(name)
    driver.find_element(*RegistrationPageLocators.EMAIL_FIELD).send_keys(email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_FIELD).send_keys(password)
    driver.find_element(*RegistrationPageLocators.SUBMIT_BUTTON).click()

    # После успешной регистрации попадаем на страницу входа.
    # Ждём поле Email — это надёжнее, чем заголовок «Вход»,
    # и даём сайту больше времени (сегодня он отвечает медленно).
    wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_FIELD))

    return {"name": name, "email": email, "password": password, "driver": driver}


@pytest.fixture
def logged_in_user(driver, new_user):
    """Даёт залогиненного пользователя: регистрирует и входит в аккаунт."""
    driver.get(BASE_URL)
    wait = WebDriverWait(driver, 10)
    wait.until(EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON_MAIN))
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    login_user(driver, new_user["email"], new_user["password"])
    return new_user
