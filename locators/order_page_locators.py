from selenium.webdriver.common.by import By

class OrderFeedLocators:

    # Лента заказов (заголовок)
    ORDER_FEED_HEADER = (By.XPATH, '//h1[text()="Лента заказов"]')

    # Окно состава заказа
    ORDER_DETAILS_MODAL = (By.XPATH, '//p[text()="Cостав"]')

    # Выполнено за все время
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")

    # Выполнено за сегодня
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")

    # Заказы в работе
    ORDER_IN_PROGRESS = (By.XPATH, ".//li[contains(@class, 'text_type_digits-default')]")

    # Один заказ в истории
    ONE_ORDER_HISTORY = (By.XPATH, ".//li[contains(@class, 'OrderHistory_listItem__2x95r')][1]")

    # Все заказы в истории
    FULL_ORDERS_HISTORY = (By.XPATH, './/p[contains(@class, "text_type_digits-default")]')

