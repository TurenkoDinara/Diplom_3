import allure
from selenium.webdriver.common.by import By

from data.data import Urls
from .base_page import BasePage


class LoginPage(BasePage):

    EMAIL = (By.NAME, "name")
    PASSWORD = (By.NAME, "Пароль")
    LOGIN_BTN = (By.XPATH, "//button[text()='Войти']")

    @allure.step("Открыть страницу логина")
    def open_login(self):
        self.open(Urls.LOGIN_URL)

    @allure.step("Выполнить логин с email: {email}")
    def do_login(self, email, password):
        with allure.step("Ввести email"):
            self.wait_visible(self.EMAIL).send_keys(email)
        with allure.step("Ввести пароль"):
            self.wait_visible(self.PASSWORD).send_keys(password)
        with allure.step("Нажать кнопку 'Войти'"):
            self.wait_click(self.LOGIN_BTN)

    @allure.step("Дождаться загрузки страницы логина")
    def wait_for_login_page_loaded(self, timeout=10):
        """Явное ожидание загрузки страницы логина"""
        return self.wait.until(
            lambda driver: self.wait_visible(self.EMAIL).is_displayed() and
                          self.wait_visible(self.PASSWORD).is_displayed()
        )

    @allure.step("Проверить что находимся на странице логина")
    def is_login_page(self):
        """Проверка что текущая страница - страница логина"""
        return self.driver.current_url == Urls.LOGIN_URL