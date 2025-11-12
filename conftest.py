import allure
import pytest
import requests
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from data.data import Urls, Endpoints
from data.generator import Person
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


class WebDriverFactory:
    """Фабрика для создания WebDriver с автоматическим управлением драйверами"""

    @staticmethod
    def get_webdriver(browser_name, headless=False):
        if browser_name.lower() == "firefox":
            options = FirefoxOptions()
            if headless:
                options.add_argument("--headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")

            # Автоматическая установка и управление Firefox драйвером
            service = FirefoxService(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service, options=options)

        elif browser_name.lower() == "chrome":
            options = ChromeOptions()
            if headless:
                options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--window-size=1920,1080")
            options.add_argument("--disable-blink-features=AutomationControlled")
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option('useAutomationExtension', False)

            # Автоматическая установка и управление Chrome драйвером
            service = ChromeService(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        else:
            raise ValueError(f"Unsupported browser: {browser_name}")

        return driver


def pytest_addoption(parser):
    """Добавление кастомных параметров командной строки"""
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Выбор браузера: 'chrome' или 'firefox'."
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Запуск в headless режиме"
    )
    parser.addoption(
        "--base-url",
        action="store",
        default="https://stellarburgers.education-services.ru/",
        help="Базовый URL тестового приложения"
    )


@pytest.fixture
def driver(request):
    """Основная фикстура для работы с браузером"""
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    base_url = request.config.getoption("--base-url")

    driver = WebDriverFactory.get_webdriver(browser_name, headless)
    driver.base_url = base_url
    driver.implicitly_wait(10)  # Увеличим неявное ожидание

    if not headless:
        driver.maximize_window()

    yield driver

    # Закрытие браузера и создание скриншота при падении
    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        try:
            allure.attach(
                driver.get_screenshot_as_png(),
                name=f"screenshot_{request.node.name}",
                attachment_type=AttachmentType.PNG
            )
        except:
            pass

    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для получения результатов теста"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture
def base_url(request):
    """Фикстура для базового URL"""
    return request.config.getoption("--base-url")


@pytest.fixture
def registered_user():
    """Фикстура для создания и удаления пользователя через API"""
    user_data = Person.create_data_correct_user()

    with allure.step("Создать пользователя через API"):
        response = requests.post(
            f"{Urls.BASE_URL}{Endpoints.CREATE_USER}",
            json=user_data
        )

        assert response.status_code == 200, f"Не удалось создать пользователя: {response.text}"

        # Добавляем токен для последующего удаления
        user_data['access_token'] = response.json()['accessToken']
        allure.attach(f"Создан пользователь: {user_data['email']}", name="User Created")

    yield user_data

    with allure.step("Удалить пользователя через API"):
        headers = {'Authorization': user_data['access_token']}
        delete_response = requests.delete(
            f"{Urls.BASE_URL}{Endpoints.DELETE_USER}",
            headers=headers
        )

        if delete_response.status_code == 202:
            allure.attach(f"Пользователь удален: {user_data['email']}", name="User Deleted")
        else:
            allure.attach(f"Не удалось удалить пользователя: {delete_response.text}",
                          name="User Deletion Warning",
                          attachment_type=allure.attachment_type.TEXT)


@pytest.fixture
def authorized_user(driver):
    """Фикстура для авторизации пользователя через UI"""
    user = Person.create_data_correct_user()
    login_page = LoginPage(driver)

    with allure.step("Создать и авторизовать пользователя через UI"):
        # Сначала создаем пользователя через API
        response = requests.post(
            f"{Urls.BASE_URL}{Endpoints.CREATE_USER}",
            json=user
        )

        if response.status_code == 200:
            user['access_token'] = response.json()['accessToken']

        # Затем авторизуем через UI
        login_page.open_login()
        login_page.do_login(user["email"], user["password"])
        login_page.wait_for_login_page_loaded()

    yield user

    # Удаление пользователя после теста
    if 'access_token' in user:
        headers = {'Authorization': user['access_token']}
        requests.delete(
            f"{Urls.BASE_URL}{Endpoints.DELETE_USER}",
            headers=headers
        )


@pytest.fixture
def main_page(driver):
    """Фикстура для главной страницы"""
    return MainPage(driver)


@pytest.fixture
def order_feed_page(driver):
    """Фикстура для страницы ленты заказов"""
    return OrderFeedPage(driver)


@pytest.fixture
def login_page(driver):
    """Фикстура для страницы логина"""
    return LoginPage(driver)