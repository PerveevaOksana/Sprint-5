from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка «Войти в аккаунт» на главной странице
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    # Кнопка «Личный Кабинет» в шапке
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    # Кнопка «Конструктор» в шапке
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    # Логотип Stellar Burgers — svg-иконка в шапке
    LOGO_BUTTON = (By.CSS_SELECTOR, "svg[viewBox='0 0 290 50']")
    # Заголовок «Собери бургер» на главной
    MAIN_HEADER = (By.XPATH, "//h1[text()='Собери бургер']")
    # Кнопка «Оформить заказ»
    ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")

    # Вкладка «Булки»
    TAB_BUNS = (By.XPATH, "//span[contains(text(),'Булки')]")
    # Вкладка «Соусы»
    TAB_SAUCES = (By.XPATH, "//span[contains(text(),'Соусы')]")
    # Вкладка «Начинки»
    TAB_FILLINGS = (By.XPATH, "//span[contains(text(),'Начинки')]")

    @staticmethod
    def active_tab(section_name):
        """Активная вкладка раздела — её контейнер получает класс tab_type_current."""
        return (By.XPATH, f"//div[contains(@class,'tab_type_current') and .//span[contains(text(),'{section_name}')]]")


class LoginPageLocators:
    # Заголовок «Вход» на странице входа
    TITLE_LOGIN = (By.XPATH, "//h2[text()='Вход']")
    # Поле «Email» в форме входа
    EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    # Поле «Пароль» в форме входа
    PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
    # Кнопка «Войти» в форме входа
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")
    # Ссылка «Зарегистрироваться» под формой входа
    REGISTRATION_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    # Ссылка «Восстановить пароль» под формой входа
    RECOVER_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")


class RegistrationPageLocators:
    # Заголовок «Регистрация»
    TITLE_REGISTRATION = (By.XPATH, "//h2[text()='Регистрация']")
    # Поле «Имя» в форме регистрации
    NAME_FIELD = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    # Поле «Email» в форме регистрации
    EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    # Поле «Пароль» в форме регистрации
    PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
    # Кнопка «Зарегистрироваться» в форме регистрации
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    # Ссылка «Войти» под формой регистрации
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")
    # Сообщение об ошибке «Некорректный пароль»
    PASSWORD_ERROR = (By.XPATH, "//p[contains(@class,'input__error')]")


class RecoveryPageLocators:
    # Ссылка «Войти» на странице восстановления пароля
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")


class ProfilePageLocators:
    # Кнопка «Выход» в меню личного кабинета
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
