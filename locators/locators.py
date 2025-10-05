from selenium.webdriver.common.by import By


class MainPageLocators:
    PERSONAL_ACC = [By.XPATH, ".//p[contains(@class, 'AppHeader_header__linkText') and text()='Личный Кабинет']"]
    BUTTON_CONSTRUCTOR = [By.XPATH, ".//p[contains(@class, 'AppHeader_header__linkText') and text()='Конструктор']"]
    BUTTON_ORDERS_LINE = [By.XPATH, ".//p[contains(@class, 'AppHeader_header__linkText') and text()='Лента Заказов']"]
    BUTTON_MAKE_ORDER = [By.XPATH, ".//button[contains(@class, 'button_button_size_large') and text()='Оформить заказ']"]
    TITLE_BUILD_BURGER = [By.XPATH, ".//h1[text()='Соберите бургер']"]
    TITLE_ORDERS_LINE = [By.XPATH, ".//h1[text()='Лента заказов']"]
    TITLE_INGREDIENT_DETAILS = [By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]//h2[text()='Детали ингредиента']"]
    INGREDIENT = [By.XPATH, ".//a[contains(@class, 'BurgerIngredient_ingredient')]"]
    CROSS_ON_INGREDIENT_WINDOW = [By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'Modal_modal__close_modified')]"]
    MODAL_OPENED = [By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]"]
    INGREDIENT_COUNTER = [By.XPATH, ".//a[contains(@class, 'BurgerIngredient_ingredient_')]//p[contains(@class, 'counter_counter__num')]"]
    BURGER_BASKET = [By.XPATH, ".//ul[contains(@class, 'BurgerConstructor_basket')]"]
    ORDER_PLACED = [By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]//p[text()='идентификатор заказа']"]
    ORDER_NUMBER = [By.XPATH, ".//div[contains(@class, 'Modal_modal__contentBox')]/h2"]
    CLOSE_ORDER_MODAL_WINDOW = [By.XPATH, ".//button[contains(@class, 'Modal_modal__close_modified')]"]


class OrderPageLocators:
    ORDER = [By.XPATH, ".//a[contains(@class, 'OrderHistory_link')]"]
    ORDER_DETAILS = [By.XPATH, ".//section[contains(@class, 'Modal_modal_opened')]//ul/li/div[contains(@class, 'Modal_imgBox')]"]
    ORDERS_IN_HISTORY = [By.XPATH, ".//div[contains(@class, 'OrderHistory_textBox')]/p[@class='text text_type_digits-default']"]
    ALL_TIME_COUNTER_BEFORE = [By.XPATH, ".//div/p[text()='Выполнено за все время:']/following-sibling::p"]
    ALL_TIME_COUNTER_FIND = [By.XPATH, ".//div/p[text()='Выполнено за все время:']/following-sibling::p[text()='{}']"]
    TODAY_COUNTER_BEFORE = [By.XPATH, ".//div/p[text()='Выполнено за сегодня:']/following-sibling::p"]
    TODAY_COUNTER_FIND = [By.XPATH, ".//div/p[text()='Выполнено за сегодня:']/following-sibling::p[text()='{}']"]
    ORDERS_IN_PROGRESS = [By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderListReady')]/li"]
    TITLE_ALL_ORDERS_ARE_READY = [By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderListReady')]/li[text()='Все текущие заказы готовы!']"]
    ORDER_LIST = [By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderListReady')]/li[text()='{}']"]


class PersonalAccountPageLocators:
    PERSONAL_ACC = [By.XPATH, ".//p[contains(@class, 'AppHeader_header__linkText') and text()='Личный Кабинет']"]
    BUTTON_MAKE_ORDER = [By.XPATH, ".//button[contains(@class, 'button_button_size_large') and text()='Оформить заказ']"]
    ACC_EMAIL_FIELD = [By.CSS_SELECTOR, "input[type=text]"]
    ACC_PASSWORD_FIELD = [By.CSS_SELECTOR, "input[type=password]"]
    LOGIN_BUTTON = [By.XPATH, ".//button[contains(@class, 'button_button_size_medium') and text()='Войти']"]
    PROFILE_LIST_LOGIN = [By.XPATH, ".//label[text()='Логин']/parent::div/input[@value]"]
    ORDER_HISTORY_BUTTON = [By.XPATH, ".//a[@href='/account/order-history']"]
    EXIT_BUTTON = [By.XPATH, ".//button[contains(@class, 'Account_button__14Yp3') and text()='Выход']"]


class PasswordPageLocators:
    PERSONAL_ACC = [By.XPATH, ".//p[contains(@class, 'AppHeader_header__linkText') and text()='Личный Кабинет']"]
    RESET_PASS_PASSWORD_LINK = [By.XPATH, ".//a[contains(@class, 'Auth_link') and text()='Восстановить пароль']"]
    RECOVER_PASS_BUTTON = [By.XPATH, ".//button[contains(@class, 'button_button_size_medium') and text()='Восстановить']"]
    EMAIL_FIELD_PASS = [By.CSS_SELECTOR, "input[type=text]"]
    SAVE_BUTTON = [By.XPATH, ".//button[contains(@class, 'button_button_size_medium') and text()='Сохранить']"]
    SHOW_HIDE_PASSWORD_BUTTON = [By.XPATH, ".//form//label[text()='Пароль']//following::*[local-name()='svg']"]
    PASSWORD_FIELD_EYE = [By.XPATH, ".//div[contains(@class, 'input_status_active')]"]