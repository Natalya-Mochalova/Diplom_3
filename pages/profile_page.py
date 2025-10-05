import allure
from locators.locators import PersonalAccountPageLocators
from pages.base_page import BasePage


class ProfilePage(BasePage):
    @allure.step("Авторизация в личном кабинете")
    def personal_account_login(self, email, password):
        self.click_on_element(PersonalAccountPageLocators.PERSONAL_ACC)
        self.enter_value_to_field(PersonalAccountPageLocators.ACC_EMAIL_FIELD, email)
        self.enter_value_to_field(PersonalAccountPageLocators.ACC_PASSWORD_FIELD, password)
        self.click_on_element(PersonalAccountPageLocators.LOGIN_BUTTON)
        self.find_element_visibility_with_waiting(PersonalAccountPageLocators.BUTTON_MAKE_ORDER)

    @allure.step("Переход в Личный Кабинет")
    def go_to_personal_account(self):
        self.click_on_element(PersonalAccountPageLocators.PERSONAL_ACC)

    @allure.step("Получаем значение из поля Логин в Личном Кабинете")
    def get_login_field_value(self):
        element = self.find_element_visibility_with_waiting(PersonalAccountPageLocators.PROFILE_LIST_LOGIN).get_attribute('value')
        return element

    @allure.step("Переход в Историю заказов")
    def go_to_order_history(self):
        self.click_on_element(PersonalAccountPageLocators.ORDER_HISTORY_BUTTON)

    @allure.step("Кликаем по кнопке Выход")
    def click_on_exit_button(self):
        self.click_on_element(PersonalAccountPageLocators.EXIT_BUTTON)

    @allure.step("Ищем кнопку Войти")
    def check_login_button(self):
        return self.find_element_visibility_with_waiting(PersonalAccountPageLocators.LOGIN_BUTTON)
    