import allure


class TestOrderFeed:

    @allure.feature('Лента заказов')
    @allure.story('Счетчики заказов')
    @allure.title("Проверка увеличения счетчика 'Выполнено за все время' при создании нового заказа")
    @allure.description("При создании нового заказа счетчик 'Выполнено за все время' должен увеличиться")
    def test_total_orders_counter_increases_after_order_creation(self, driver, registered_user, main_page,
                                                                 order_feed_page, login_page):
        with allure.step("Получить данные зарегистрированного пользователя"):
            user_data = registered_user

        with allure.step("Открыть главную страницу"):
            main_page.open_main()

        with allure.step("Нажать кнопку 'Войти в аккаунт'"):
            main_page.click_login_button()

        with allure.step("Авторизоваться с данными пользователя"):
            login_page.wait_for_login_page_loaded()
            login_page.do_login(user_data["email"], user_data["password"])

        with allure.step("Проверить что авторизация прошла успешно (виден конструктор)"):
            main_page.wait_for_constructor_visible()

        with allure.step("Перейти в ленту заказов"):
            main_page.click_order_feed()

        with allure.step("Дождаться загрузки ленты заказов"):
            order_feed_page.wait_for_feed_loaded()

        with allure.step("Сохранить начальные значения счетчиков"):
            initial_total = order_feed_page.get_total_all_time()
            initial_today = order_feed_page.get_total_today()

            allure.attach(f"Начальное значение 'Все время': {initial_total}", name="Initial Total")
            allure.attach(f"Начальное значение 'Сегодня': {initial_today}", name="Initial Today")

        with allure.step("Вернуться в конструктор"):
            main_page.click_constructor()
            main_page.wait_for_constructor_visible()

        with allure.step("Создать заказ через UI (новый метод)"):
            order_number = main_page.create_order_ui()
            allure.attach(f"Создан заказ №: {order_number}", name="Order Number")

        with allure.step("Перейти в ленту заказов"):
            main_page.click_order_feed()
            order_feed_page.wait_for_feed_loaded()

        with allure.step("Дождаться обновления счетчиков"):
            order_feed_page.wait_for_counters_update(initial_total, initial_today)

        with allure.step("Проверить увеличение счетчика 'Выполнено за все время'"):
            final_total = order_feed_page.get_total_all_time()
            allure.attach(f"Финальное значение 'Все время': {final_total}", name="Final Total")

            assert final_total > initial_total, (
                f"Счетчик 'Выполнено за все время' не увеличился. "
                f"Было: {initial_total}, Стало: {final_total}"
            )

    @allure.feature('Лента заказов')
    @allure.story('Счетчики заказов')
    @allure.title("Проверка увеличения счетчика 'Выполнено за сегодня' при создании нового заказа")
    @allure.description("При создании нового заказа счётчик 'Выполнено за сегодня' должен увеличиться")
    def test_today_orders_counter_increases_after_order_creation(self, driver, registered_user, main_page,
                                                                 order_feed_page, login_page):
        with allure.step("Получить данные зарегистрированного пользователя"):
            user_data = registered_user

        with allure.step("Открыть главную страницу и авторизоваться"):
            main_page.open_main()
            main_page.click_login_button()
            login_page.wait_for_login_page_loaded()
            login_page.do_login(user_data["email"], user_data["password"])
            main_page.wait_for_constructor_visible()

        with allure.step("Перейти в ленту заказов"):
            main_page.click_order_feed()
            order_feed_page.wait_for_feed_loaded()

        with allure.step("Сохранить начальные значения счетчиков"):
            initial_total = order_feed_page.get_total_all_time()
            initial_today = order_feed_page.get_total_today()
            allure.attach(f"Начальное значение 'Все время': {initial_total}", name="Initial Total")
            allure.attach(f"Начальное значение 'Сегодня': {initial_today}", name="Initial Today")

        with allure.step("Вернуться в конструктор и создать заказ"):
            main_page.click_constructor()
            main_page.wait_for_constructor_visible()
            order_number = main_page.create_order_ui()
            allure.attach(f"Создан заказ №: {order_number}", name="Order Number")

        with allure.step("Перейти в ленту заказов и дождаться обновления счётчиков"):
            main_page.click_order_feed()
            order_feed_page.wait_for_feed_loaded()
            order_feed_page.wait_for_counters_update(initial_total, initial_today)

        with allure.step("Проверить увеличение счётчика 'Выполнено за сегодня'"):
            final_today = order_feed_page.get_total_today()
            allure.attach(f"Финальное значение 'Сегодня': {final_today}", name="Final Today")

            assert final_today > initial_today, (
                f"Счётчик 'Выполнено за сегодня' не увеличился. "
                f"Было: {initial_today}, Стало: {final_today}"
            )


    @allure.feature('Лента заказов')
    @allure.story('Заказы в работе')
    @allure.title("Проверка появления заказа в разделе 'В работе' после оформления")
    @allure.description("После оформления заказа его номер должен появиться в разделе 'В работе'")
    def test_order_appears_in_progress_section_after_creation(self, driver, registered_user,
                                                              main_page, order_feed_page, login_page):
        with allure.step("Получить данные зарегистрированного пользователя"):
            user_data = registered_user

        with allure.step("Открыть главную страницу и авторизоваться"):
            main_page.open_main()
            main_page.click_login_button()
            login_page.wait_for_login_page_loaded()
            login_page.do_login(user_data["email"], user_data["password"])
            main_page.wait_for_constructor_visible()

        with allure.step("Перейти в ленту заказов и сохранить текущие заказы 'В работе'"):
            main_page.click_order_feed()
            order_feed_page.wait_for_feed_loaded()
            initial_orders_in_progress = order_feed_page.get_orders_in_progress()
            allure.attach(str(initial_orders_in_progress), name="Initial Orders In Progress")

        with allure.step("Вернуться в конструктор и создать заказ"):
            main_page.click_constructor()
            main_page.wait_for_constructor_visible()
            main_page.wait_order_button_active()
            order_number = main_page.create_order_ui()
            allure.attach(f"Создан заказ №: {order_number}", name="Order Number")

        with allure.step("Перейти в ленту заказов и дождаться появления нового заказа в 'В работе'"):
            main_page.click_order_feed()
            order_feed_page.wait_for_feed_loaded()
            real_order_number = order_feed_page.wait_for_new_order_in_progress(initial_orders_in_progress)

        with allure.step("Проверить, что заказ появился в разделе 'В работе'"):
            current_orders_in_progress = order_feed_page.get_orders_in_progress()
            allure.attach(str(current_orders_in_progress), name="Final Orders In Progress")

            assert real_order_number in current_orders_in_progress, (
                f"Заказ №{real_order_number} не найден в разделе 'В работе'."
            )


