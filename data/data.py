class Urls:
    BASE_URL = 'https://stellarburgers.education-services.ru/'# главная страница
    FEED_URL = f"{BASE_URL}feed"                              # лента заказов
    PROFILE_URL = f"{BASE_URL}account/profile"                # личный кабинет
    REGISTER_URL = f"{BASE_URL}register"                      # регистрация пользователя
    RECOVERY_URL = f"{BASE_URL}forgot-password"               # восстановление пароля
    RESET_PASSWORD_URL = f"{BASE_URL}reset-password"          # сброс пароля
    LOGIN_URL = f"{BASE_URL}login"                            # авторизация


    HISTOPY_ORDERS_URL = f"{BASE_URL}account/order-history"   # история заказов

class Endpoints:
    CREATE_USER = 'api/auth/register'
    LOGIN = 'api/auth/login'
    DELETE_USER = 'api/auth/user'
    CREATE_ORDER = 'api/orders'
    GET_ORDERS = 'api/orders'
    GET_USER_ORDERS = 'api/orders'
    GET_ALL_ORDERS = 'api/orders/all'

class Ingredients:
    FLUORESCENT_BUN = "61c0c5a71d1f82001bdaaa6d"
    TRADITIONAL_SAUCE = "61c0c5a71d1f82001bdaaa72"
    BEEF_METEORITE = "61c0c5a71d1f82001bdaaa7a"