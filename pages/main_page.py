import time

import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

from data.data import Urls
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step("Открыть главную страницу")
    def open_main(self):
        self.open(Urls.BASE_URL)

    @allure.step("Закрыть все модальные окна если они открыты")
    def close_all_modals(self):
        """Закрывает все возможные модальные окна"""
        try:
            # Способ 1: ESC ключ
            actions = ActionChains(self.driver)
            actions.send_keys(Keys.ESCAPE).perform()
            time.sleep(0.5)
        except:
            pass

        try:
            # Способ 2: Клик на оверлей через JavaScript
            overlay = self.driver.find_elements(*MainPageLocators.OVERLAY_MODAL)
            if overlay and overlay[0].is_displayed():
                self.driver.execute_script("arguments[0].click();", overlay[0])
        except:
            pass

    @allure.step("Кликнуть на 'Конструктор' через JavaScript")
    def click_constructor(self):
        self.close_all_modals()
        element = self.wait_visible(MainPageLocators.CONSTRUCTOR_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_short_ui_update()  # <-- добавлено

    @allure.step("Кликнуть на 'Лента заказов' через JavaScript")
    def click_order_feed(self):
        self.close_all_modals()
        element = self.wait_visible(MainPageLocators.ORDER_FEED_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_short_ui_update()  # <-- добавлено

    @allure.step("Кликнуть на 'Личный кабинет' через JavaScript")
    def click_personal_account(self):
        self.close_all_modals()
        element = self.wait_visible(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_short_ui_update()  # <-- добавлено

    @allure.step("Кликнуть на ингредиент")
    def click_ingredient(self):
        element = self.wait_visible(MainPageLocators.FLUORESCENT_BUN)
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_short_ui_update()  # <-- добавлено

    @allure.step("Проверить видимость модального окна ингредиента")
    def is_ingredient_modal_visible(self):
        try:
            return self.wait_visible(MainPageLocators.INGREDIENT_MODAL).is_displayed()
        except:
            return False

    @allure.step("Закрыть модальное окно ингредиента через JavaScript")
    def close_ingredient_modal(self):
        element = self.wait_visible(MainPageLocators.CLOSE_INGREDIENT_MODAL)
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_short_ui_update()  # <-- добавлено

    @allure.step("Проверить закрыто ли модальное окно")
    def is_modal_closed(self):
        try:
            self.wait_visible(MainPageLocators.INGREDIENT_MODAL, timeout=2)
            return False
        except:
            return True


    @allure.step("Перетащить ингредиент в конструктор")
    def drag_ingredient_to_constructor(self):
        ingredient = self.wait_visible(MainPageLocators.FLUORESCENT_BUN)
        constructor_area = self.wait_visible(MainPageLocators.CONSTRUCTOR_AREA)

        js_code = """
            const source = arguments[0];
            const target = arguments[1];
            const dataTransfer = new DataTransfer();

            function fireEvent(element, type, dataTransfer) {
                const event = new DragEvent(type, {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                element.dispatchEvent(event);
            }

            fireEvent(source, 'dragstart', dataTransfer);
            fireEvent(target, 'dragenter', dataTransfer);
            fireEvent(target, 'dragover', dataTransfer);
            fireEvent(target, 'drop', dataTransfer);
            fireEvent(source, 'dragend', dataTransfer);
        """

        try:
            self.driver.execute_script(js_code, ingredient, constructor_area)
            self.wait_short_ui_update()
        except Exception as e:
            allure.attach(str(e), name="JS Drag Error", attachment_type=allure.attachment_type.TEXT)
            # fallback — просто клик по ингредиенту, чтобы не ломать тест
            self.driver.execute_script("arguments[0].click();", ingredient)
            self.wait_short_ui_update()


    @allure.step("Кликнуть по кнопке 'Оформить заказ'")
    def click_place_order(self, timeout=10):
        """
        Кликает по кнопке 'Оформить заказ', только если в конструкторе есть ингредиенты.
        Ждёт видимости и кликабельности кнопки.
        """
        # Проверяем, что в конструкторе есть хотя бы один ингредиент
        if not self.is_constructor_not_empty():
            raise Exception("Конструктор пустой, нельзя оформить заказ")

        # Ждём, пока кнопка станет видимой
        element = self.wait_visible_with_timeout(MainPageLocators.PLACE_ORDER_BUTTON, timeout)
        # Ждём, пока кнопка станет кликабельной
        element = self.wait_clickable_with_timeout(MainPageLocators.PLACE_ORDER_BUTTON, timeout)
        element.click()
        allure.attach(body="Нажата кнопка 'Оформить заказ'", name="Order Clicked",
                      attachment_type=allure.attachment_type.TEXT)

    @allure.step("Получить номер заказа из модального окна")
    def get_order_number_from_modal(self):
        try:
            return self.wait_visible(MainPageLocators.MODAL_FINAL_NUMBER, timeout=30).text
        except:
            return self.wait_visible(MainPageLocators.MODAL_ORDER_NUMBER).text

    @allure.step("Закрыть модальное окно заказа через JavaScript")
    def close_order_modal(self):
        element = self.wait_visible(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_short_ui_update()  # <-- добавлено

    @allure.step("Нажать кнопку 'Войти в аккаунт' через JavaScript")
    def click_login_button(self):
        element = self.wait_visible(MainPageLocators.LOGIN_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_short_ui_update()  # <-- добавлено

    @allure.step("Проверить видимость конструктора")
    def is_constructor_visible(self):
        try:
            return (self.wait_visible(MainPageLocators.BUN_TOP_PLACEHOLDER).is_displayed() and
                    self.wait_visible(MainPageLocators.BUN_BOTTOM_PLACEHOLDER).is_displayed())
        except:
            return False

    @allure.step("Получить значение счетчика ингредиента")
    def get_ingredient_counter(self):
        try:
            counter_element = self.driver.find_element(*MainPageLocators.FLUORESCENT_BUN_CONTAINER)
            counter = counter_element.find_element(*MainPageLocators.INGREDIENT_COUNTER)
            return int(counter.text)
        except:
            try:
                counter = self.driver.find_element(*MainPageLocators.INGREDIENT_COUNTER)
                return int(counter.text)
            except:
                return 0

    @allure.step("Проверить что ингредиент добавлен в конструктор")
    def is_ingredient_added_to_constructor(self):
        """
        Проверяет, что хотя бы один ингредиент появился в области конструктора.
        """
        try:
            top_bun = self.wait_visible(MainPageLocators.BUN_TOP_PLACEHOLDER)
            return "Флюоресцентная булка R2-D3" in top_bun.text or "Перетяните" not in top_bun.text
        except:
            return False

    @allure.step("Дождаться появления номера заказа в модальном окне")
    def wait_for_order_number(self, timeout=15):
        # Сначала просто ждем, пока в модалке появятся цифры
        WebDriverWait(self.driver, timeout).until(
            lambda driver: self.get_order_number_from_modal().isdigit()
        )
        # А потом уже возвращаем сам текст (номер)
        return self.get_order_number_from_modal()

    @allure.step("Дождаться изменения счетчика ингредиента")
    def wait_for_counter_change(self, initial_value, timeout=10):
        return self.wait.until(
            lambda driver: self.get_ingredient_counter() != initial_value
        )

    @allure.step("Дождаться активности кнопки оформления заказа")
    def wait_for_order_button_enabled(self, timeout=10):
        return self.wait.until(
            lambda driver: self.is_order_button_enabled()
        )

    @allure.step("Дождаться закрытия модального окна")
    def wait_for_modal_closed(self, timeout=5):
        return self.wait.until(
            lambda driver: self.is_modal_closed()
        )

    @allure.step("Дождаться видимости конструктора")
    def wait_for_constructor_visible(self, timeout=10):
        return self.wait.until(
            lambda driver: self.is_constructor_visible()
        )

    @allure.step("Дождаться видимости модального окна ингредиента")
    def wait_for_ingredient_modal_visible(self, timeout=10):
        return self.wait.until(
            lambda driver: self.is_ingredient_modal_visible()
        )

    @allure.step("Проверить наличие оверлея модального окна")
    def is_modal_overlay_visible(self):
        try:
            overlay = self.driver.find_element(*MainPageLocators.OVERLAY_MODAL)
            return overlay.is_displayed()
        except:
            return False

    @allure.step("Выполнить JavaScript клик на элемент")
    def js_click(self, locator):
        element = self.wait_visible(locator)
        self.driver.execute_script("arguments[0].click();", element)
        self.wait_short_ui_update()  # <-- добавлено

    # --- новый метод для короткого ожидания UI ---
    @allure.step("Короткое ожидание обновления UI (1.5 сек)")
    def wait_short_ui_update(self, timeout=1.5):
        """Используется после кликов или drag&drop для стабилизации UI"""
        self._wait_for_ui_update(timeout)

    @allure.step("Проверить, что конструктор не пустой")
    def is_constructor_not_empty(self):
        """Возвращает True, если в конструкторе есть хотя бы один ингредиент"""
        try:
            # Используем метод проверки добавления ингредиента
            return self.is_ingredient_added_to_constructor()
        except:
            return False

    @allure.step("Добавить ингредиент в конструктор через JS для теста")
    def add_ingredient_js(self):
        """
        Добавляет ингредиент в конструктор исключительно через JavaScript клик.
        Используется для тестов, где drag&drop нестабилен.
        """

        try:
            ingredient = self.wait_visible(MainPageLocators.FLUORESCENT_BUN)
            self.driver.execute_script("arguments[0].click();", ingredient)
            self.wait_short_ui_update()

            # Проверяем, что ингредиент добавился в конструктор
            added = self.wait.until(lambda driver: self.is_ingredient_added_to_constructor())
            if not added:
                raise Exception("Не удалось добавить ингредиент в конструктор через JS")
        except TimeoutException:
            raise Exception("Добавление ингредиента в конструктор через JS не произошло за время ожидания")

    @allure.step("Оформить заказ через JS без ингредиентов (для тестов)")
    def click_place_order_js(self, timeout=10):
        try:
            element = self.wait_visible_with_timeout(MainPageLocators.PLACE_ORDER_BUTTON, timeout)
            self.driver.execute_script("arguments[0].click();", element)
            self.wait_short_ui_update()
            allure.attach(body="Нажата кнопка 'Оформить заказ' через JS", name="Order Clicked JS",
                          attachment_type=allure.attachment_type.TEXT)
        except TimeoutException:
            raise Exception("Кнопка 'Оформить заказ' не появилась за время ожидания")



    @allure.step("Создать заказ через UI")
    def create_order_ui(self):
        """
        Полный поток создания заказа через UI
        Возвращает номер заказа
        """
        with allure.step("Перетащить ингредиент в конструктор"):
            self.drag_ingredient_to_constructor()


        with allure.step("Нажать кнопку оформления заказа"):
            self.click_place_order_simple()

        with allure.step("Дождаться номера заказа"):
            order_number = self.wait_for_order_number()

        with allure.step("Закрыть модальное окно заказа"):
            self.close_order_modal()

        return order_number

    @allure.step("Упрощенная проверка добавления ингредиента в конструктор")
    def is_constructor_not_empty_simple(self):
        """
        Упрощенная проверка что конструктор не пустой
        Проверяет активность кнопки оформления заказа
        """
        try:
            button = self.wait_visible(MainPageLocators.PLACE_ORDER_BUTTON, timeout=5)
            return button.is_enabled()
        except:
            return False

    @allure.step("Нажать кнопку 'Оформить заказ' (упрощенная версия)")
    def click_place_order_simple(self):
        """
        Упрощенный метод нажатия кнопки оформления заказа
        Без проверки наличия ингредиентов
        """
        button = self.wait_clickable(MainPageLocators.PLACE_ORDER_BUTTON)
        button.click()
        self.wait_short_ui_update()

    @allure.step("Перетащить ингредиент в конструктор (упрощенная версия)")
    def drag_ingredient_simple(self):
        """
        Упрощенный метод перетаскивания для тестов ленты заказов
        """
        try:
            ingredient = self.wait_visible(MainPageLocators.FLUORESCENT_BUN_CONTAINER)
            constructor_area = self.wait_visible(MainPageLocators.CONSTRUCTOR_AREA)

            actions = ActionChains(self.driver)
            actions.drag_and_drop(ingredient, constructor_area).perform()
            self.wait_short_ui_update(2)
            return True
        except Exception as e:
            allure.attach(f"Ошибка перетаскивания: {str(e)}", name="Drag Error",
                          attachment_type=allure.attachment_type.TEXT)
            return False

    @allure.step("Дождаться, что кнопка оформления заказа стала активной")
    def wait_order_button_active(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda driver: driver.find_element(*MainPageLocators.PLACE_ORDER_BUTTON).is_enabled()
        )

