from selenium.webdriver.common.by import By

class MainPageLocators:
    # Личный кабинет
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    # Конструктор
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    # Лента заказов
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")

    # Окно "Детали ингредиента"
    INGREDIENT_MODAL = (By.XPATH, "//h2[text()='Детали ингредиента']")

    # Кнопка закрытия окна "Детали ингредиента" 
    CLOSE_INGREDIENT_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]//button")

    # Оверлей модального окна
    OVERLAY_MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")

    # Флюоресцентная булка
    FLUORESCENT_BUN = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']")

    # Перетяни булочку сюда (верх)
    BUN_TOP_PLACEHOLDER = (By.XPATH, "//span[@class='constructor-element__text' and text()='Перетяните булочку сюда (верх)']")

    # Перетяни булочку сюда (низ)
    BUN_BOTTOM_PLACEHOLDER = (By.XPATH, "//span[@class='constructor-element__text' and text()='Перетяните булочку сюда (низ)']")

    # Контейнер флюоресцентной булки
    FLUORESCENT_BUN_CONTAINER = (By.XPATH,
                                 "//a[contains(@href, 'ingredient') and .//img[@alt='Флюоресцентная булка R2-D3']]")

    # Конструктор - область для перетаскивания
    CONSTRUCTOR_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket__')]")

    # Кнопка "Оформить заказ"
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    # Кнопка "Войти в аккаунт"
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")

    # Модальное окно заказа
    MODAL_ORDER_NUMBER = (By.XPATH, ".//h2[contains(@class, 'Modal_modal__title_shadow__3ikwq')]")
    MODAL_TEMPORARY_NUMBER = (By.XPATH, "//h2[text()='9999']")
    MODAL_FINAL_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shadow__3ikwq') and not(text()='9999')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]//button")

    # Счетчик ингредиента (цифра на кружке)
    INGREDIENT_COUNTER = (By.XPATH, ".//a[contains(@href, 'ingredient')]//p[contains(@class, 'counter_counter__')]")
