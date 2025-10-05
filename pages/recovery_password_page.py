import allure
from data import UserData
from locators.locators import PasswordPageLocators
from pages.base_page import BasePage


class RecoveryPasswordPage(BasePage):
    @allure.step("Кликаем по кнопке Личный кабинет и затем на ссылку Восстановить пароль")
    def click_on_restore_password_link_from_personal_account(self):
        self.click_on_element(PasswordPageLocators.PERSONAL_ACC)
        self.click_on_element(PasswordPageLocators.RESET_PASS_PASSWORD_LINK)

    @allure.step("Вводим почту в поле Email и кликаем по кнопке Восстановить")
    def input_email_and_click_on_button_restore(self):
        self.click_on_restore_password_link_from_personal_account()
        self.enter_value_to_field(PasswordPageLocators.EMAIL_FIELD_PASS, UserData.USER_EMAIL)
        self.click_on_element(PasswordPageLocators.RECOVER_PASS_BUTTON)

    @allure.step("Проверяем наличие кнопки Сохранить на странице")
    def check_button_save_on_page(self):
        return self.find_element_visibility_with_waiting(PasswordPageLocators.SAVE_BUTTON)

    @allure.step("Кликнуть по иконке скрыть/показать пароль")
    def click_on_visible_password_eye(self):
        self.click_on_restore_password_link_from_personal_account()
        self.input_email_and_click_on_button_restore()
        self.click_on_element(PasswordPageLocators.SHOW_HIDE_PASSWORD_BUTTON)

    @allure.step("Проверка, что поле стало активным")
    def check_field_is_active(self):
        return self.find_element_visibility_with_waiting(PasswordPageLocators.PASSWORD_FIELD_EYE)
    