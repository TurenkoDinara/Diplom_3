from selenium.webdriver.common.by import By

class AuthPageLocators:

    # Кнопка "Войти"
    LOGIN_BUTTON = (By.XPATH, "//button[text() = 'Войти']")

    # Кнопка зарегистрироваться
    REGISTRATION_BUTTON = (By.XPATH, "//a[text() = 'Зарегистрироваться']")

    # Кнопка "Восстановить пароль"
    RECOVER_BUTTON = (By.XPATH, "//a[text() = 'Восстановить пароль']")

    # Форма авторизации пользователя
    AUTH_BUTTON = (By.XPATH, ".//div[@class = 'Auth_login__3hAey']")

    # Поле для ввода email
    EMAIL_UNPUT = (By.XPATH, ".//input[@name = 'name']")

    # Поле для ввода пароля
    PASSWORD_INPUT = (By.XPATH, ".//input[@name = 'Пароль']")
