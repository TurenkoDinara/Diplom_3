import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data.data import Urls


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = Urls.BASE_URL
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть URL: {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Кликнуть на элемент {locator}")
    def wait_click(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Дождаться видимости элемента {locator}")
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться присутствия элемента {locator}")
    def wait_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Дождаться кликабельности элемента {locator}")
    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))


    @allure.step('Выполнить JavaScript drag-and-drop')
    def _execute_javascript_drag_and_drop(self, source_element, target_element):
        """Упрощенный JavaScript drag&drop"""
        script = """
            var source = arguments[0];
            var target = arguments[1];

            var dragStart = new Event('dragstart', { bubbles: true });
            var dragOver = new Event('dragover', { bubbles: true });
            var drop = new Event('drop', { bubbles: true });

            source.dispatchEvent(dragStart);
            target.dispatchEvent(dragOver);
            target.dispatchEvent(drop);
        """
        self.driver.execute_script(script, source_element, target_element)

    @allure.step('Ждать обновления UI')
    def _wait_for_ui_update(self, timeout=2):
        """Короткое ожидание обновления интерфейса"""
        import time
        time.sleep(timeout)

    @allure.step("Найти элемент с ожиданием {locator}")
    def find_element_with_wait(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step('Ждать загрузки страницы')
    def wait_for_page_load(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.execute_script('return document.readyState') == 'complete'
        )

    @allure.step('Выполнить JavaScript код')
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("Дождаться видимости элемента {locator} с таймаутом {timeout} сек")
    def wait_visible_with_timeout(self, locator, timeout=30):
        """Явное ожидание элемента с кастомным таймаутом"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться кликабельности элемента {locator} с таймаутом {timeout} сек")
    def wait_clickable_with_timeout(self, locator, timeout=30):
        """Явное ожидание кликабельности элемента с кастомным таймаутом"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Ждать кратковременное обновление UI")
    def wait_short_ui_update(self, timeout=1.5):
        """Используется после кликов или drag&drop для стабилизации UI без влияния на старые тесты"""
        self._wait_for_ui_update(timeout)