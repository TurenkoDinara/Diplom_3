import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from data.data import Urls
from locators.order_page_locators import OrderFeedLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    @allure.step("Открыть страницу ленты заказов")
    def open_feed(self):
        self.open(Urls.FEED_URL)

    @allure.step("Получить количество заказов за все время")
    def get_total_all_time(self):
        try:
            return int(self.wait_visible(OrderFeedLocators.TOTAL_ORDERS_COUNTER).text)
        except Exception:
            return 0

    @allure.step("Получить количество заказов за сегодня")
    def get_total_today(self):
        try:
            return int(self.wait_visible(OrderFeedLocators.TODAY_ORDERS_COUNTER).text)
        except Exception:
            return 0

    @allure.step("Получить все заказы в работе")
    def get_orders_in_progress(self):
        """Возвращает список заказов, отображающихся в блоке 'В работе'."""
        try:
            elements = self.driver.find_elements(*OrderFeedLocators.ORDER_IN_PROGRESS)
            return [el.text.strip() for el in elements if el.text.strip()]
        except Exception:
            return []

    @allure.step("Проверить, есть ли заказ {order_number} в разделе 'В работе'")
    def is_order_in_progress(self, order_number):
        orders = self.get_orders_in_progress()
        return any(str(order_number) in order for order in orders)

    @allure.step("Кликнуть на первый заказ в ленте")
    def click_first_order(self):
        self.wait_click(OrderFeedLocators.ONE_ORDER_HISTORY)

    @allure.step("Проверить видимость деталей заказа")
    def is_order_details_visible(self):
        try:
            element = self.wait_visible(OrderFeedLocators.ORDER_DETAILS_MODAL)
            return element.is_displayed()
        except Exception:
            return False

    @allure.step("Проверить видимость страницы ленты заказов")
    def is_feed_page_visible(self):
        try:
            header = self.wait_visible(OrderFeedLocators.ORDER_FEED_HEADER)
            return header.is_displayed()
        except Exception:
            return False

    @allure.step("Дождаться загрузки ленты заказов")
    def wait_for_feed_loaded(self, timeout=10):
        """Ждет появления заголовка ленты заказов."""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(lambda driver: self.is_feed_page_visible())

    @allure.step("Дождаться обновления счетчиков заказов")
    def wait_for_counters_update(self, initial_total, initial_today, timeout=60):
        """
        Активно ждет изменения хотя бы одного счетчика:
        'Выполнено за всё время' или 'Выполнено за сегодня'.
        Поддерживает WebSocket-задержки (особенно важно для Firefox).
        """
        wait = WebDriverWait(self.driver, timeout, poll_frequency=2)

        def counters_updated(driver):
            total_now = self.get_total_all_time()
            today_now = self.get_total_today()

            allure.attach(
                f"Промежуточное состояние:\nTotal={total_now}, Today={today_now}",
                name="Counters Debug",
                attachment_type=allure.attachment_type.TEXT
            )

            return total_now > initial_total or today_now > initial_today

        return wait.until(counters_updated)

    @allure.step("Дождаться появления заказа в разделе 'В работе'")
    def wait_for_order_in_progress(self, order_number, timeout=45):
        """Ждет появления номера заказа в блоке 'В работе'."""
        wait = WebDriverWait(self.driver, timeout, poll_frequency=2)

        def order_appeared(driver):
            orders = self.get_orders_in_progress()
            allure.attach(str(orders), name="Orders in Progress (debug)",
                          attachment_type=allure.attachment_type.TEXT)
            return any(str(order_number) in order for order in orders)

        return wait.until(order_appeared)

    @allure.step("Дождаться открытия деталей заказа")
    def wait_for_order_details_visible(self, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(lambda driver: self.is_order_details_visible())

    @allure.step("Получить текущие значения счетчиков")
    def get_current_counters(self):
        """Получить оба счетчика для логирования."""
        return {
            'total_all_time': self.get_total_all_time(),
            'total_today': self.get_total_today()
        }

    @allure.step("Получить номер последнего созданного заказа")
    def get_last_order_number(self):
        """Возвращает номер самого верхнего заказа из истории."""
        try:
            first_order = self.wait_visible((By.XPATH, ".//div[contains(@class, 'OrderHistory_listItem__')][1]//p"))
            return first_order.text.strip()
        except Exception:
            return None

    @allure.step("Дождаться появления нового реального заказа в разделе 'В работе'")
    def wait_for_new_order_in_progress(self, initial_orders, timeout=40):
        """
        Ждёт, пока в ленте 'В работе' появится новый номер заказа, отличный от тех, что были до создания заказа.
        Возвращает этот новый номер.
        """

        def new_order_loaded(driver):
            current_orders = self.get_orders_in_progress()
            # Ищем любой номер, которого НЕ было в initial_orders
            for order in current_orders:
                if order not in initial_orders:
                    return order
            return False

        return WebDriverWait(self.driver, timeout).until(new_order_loaded)