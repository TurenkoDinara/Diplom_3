import allure

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from locators.main_page_locators import MainPageLocators


class TestMainPage:

    @allure.feature('Основная функциональность')
    @allure.story('Навигация по разделам')
    @allure.title('Переход по клику на "Конструктор"')
    def test_click_constructor_navigation(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open_main()

        with allure.step("Кликнуть на 'Лента заказов' и проверить переход"):
            main_page.click_order_feed()
            assert order_feed_page.is_feed_page_visible(), "Страница ленты заказов не отображается"

        with allure.step("Кликнуть на 'Конструктор' и проверить переход"):
            main_page.click_constructor()
            assert main_page.is_constructor_visible(), "Конструктор не отображается после перехода"

    @allure.feature('Основная функциональность')
    @allure.story('Навигация по разделам')
    @allure.title('Переход по клику на раздел "Лента заказов"')
    def test_click_order_feed_navigation(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open_main()

        with allure.step("Кликнуть на 'Лента заказов'"):
            main_page.click_order_feed()

        with allure.step("Проверить что открылась страница ленты заказов"):
            assert order_feed_page.wait_for_feed_loaded(), "Лента заказов не загрузилась"
            assert order_feed_page.is_feed_page_visible(), "Заголовок ленты заказов не отображается"

    @allure.feature('Основная функциональность')
    @allure.story('Модальные окна ингредиентов')
    @allure.title('При клике на ингредиент появляется всплывающее окно с деталями')
    def test_ingredient_click_opens_modal(self, driver):
        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open_main()

        with allure.step("Кликнуть на ингредиент"):
            main_page.click_ingredient()

        with allure.step("Проверить что модальное окно с деталями ингредиента отображается"):
            assert main_page.wait_for_ingredient_modal_visible(), "Модальное окно ингредиента не отобразилось"
            assert main_page.is_ingredient_modal_visible(), "Модальное окно ингредиента не видимо"

    @allure.feature('Основная функциональность')
    @allure.story('Модальные окна ингредиентов')
    @allure.title('Всплывающее окно закрывается кликом по крестику')
    def test_ingredient_modal_closes_on_x_click(self, driver):
        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open_main()

        with allure.step("Кликнуть на ингредиент и открыть модальное окно"):
            main_page.click_ingredient()
            assert main_page.is_ingredient_modal_visible(), "Модальное окно не открылось"

        with allure.step("Закрыть модальное окно кликом по крестику"):
            main_page.close_ingredient_modal()

        with allure.step("Проверить что модальное окно закрылось"):
            assert main_page.wait_for_modal_closed(), "Модальное окно не закрылось"
            assert main_page.is_modal_closed(), "Модальное окно все еще видимо"

    @allure.feature('Основная функциональность')
    @allure.story('Счетчики ингредиентов')
    @allure.title('Проверить отображение счетчиков ингредиентов')
    def test_ingredient_counters_display_correctly(self, driver):
        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open_main()

        with allure.step("Проверить что счетчики ингредиентов корректно отображаются"):


            initial_counter = main_page.get_ingredient_counter()


            # Проверяем что метод работает и возвращает число
            assert isinstance(initial_counter, int), f"Счетчик должен быть числом, получено: {type(initial_counter)}"
            assert initial_counter >= 0, f"Счетчик не может быть отрицательным: {initial_counter}"

    @allure.feature('Основная функциональность')
    @allure.story('Счетчики ингредиентов')
    @allure.title('Проверить отображение счетчиков ингредиентов')
    def test_ingredient_counter_increases_on_add(self, driver):
        main_page = MainPage(driver)

        with allure.step("Открыть главную страницу"):
            main_page.open_main()

        with allure.step("Проверить что счетчики ингредиентов корректно отображаются"):


            initial_counter = main_page.get_ingredient_counter()


            # Проверяем что метод работает и возвращает число
            assert isinstance(initial_counter, int), f"Счетчик должен быть числом, получено: {type(initial_counter)}"
            assert initial_counter >= 0, f"Счетчик не может быть отрицательным: {initial_counter}"


    @allure.feature('Основная функциональность')
    @allure.story('Счетчики ингредиентов')
    @allure.title('Увеличение счетчика ингредиента при перетаскивании его в корзину')
    @allure.description('''
        Проверка увеличения счетчика ингредиента при drag-and-drop:
        1. Открыть главную страницу
        2. Запомнить начальное значение счетчика у ингредиента
        3. Перетащить ингредиент "Флюоресцентная булка R2-D3" в область конструктора
        4. Проверить, что значение счетчика увеличилось
        ''')
    def test_ingredient_counter_increases_on_add(self, main_page):
        """При перетаскивании ингредиента в корзину счётчик увеличивается"""

        # Открываем главную страницу
        main_page.open_main()

        # Ждем полной загрузки страницы
        main_page.wait_for_page_load()

        # Закрываем все возможные модальные окна
        main_page.close_all_modals()

        # Явно ждем появления ингредиента перед получением счетчика
        main_page.wait_visible(MainPageLocators.FLUORESCENT_BUN)

        # Получаем начальное значение счетчика
        initial_counter = main_page.get_ingredient_counter()
        allure.attach(f"Начальный счетчик: {initial_counter}", name="Initial Counter")

        # Перетаскиваем ингредиент в конструктор (используем ваш метод)
        main_page.drag_ingredient_to_constructor()

        # Ждем обновления UI после перетаскивания
        main_page.wait_short_ui_update()

        # Получаем новое значение счетчика
        new_counter = main_page.get_ingredient_counter()
        allure.attach(f"Новый счетчик: {new_counter}", name="New Counter")

        # Проверяем, что счетчик увеличился
        assert new_counter > initial_counter, f"Счетчик не увеличился. Было: {initial_counter}, стало: {new_counter}"
