import allure
from data import UserData
from pages.recovery_password_page import RecoveryPasswordPage


class TestPasswordRecovery:
    @allure.title("Тест на успешный переход на страницу восстановления пароля по кнопке Восстановить пароль")
    def test_recover_pass_button(self, driver):
        page = RecoveryPasswordPage(driver)
        page.click_on_restore_password_link_from_personal_account()
        actual_result = page.get_current_url()
        assert UserData.URL_FORGOT_PASSWORD in actual_result

    @allure.title("Тест на успешный ввод Email и клик по кнопке Восстановить")
    def test_email_and_recover_click(self, driver):
        page = RecoveryPasswordPage(driver)
        page.input_email_and_click_on_button_restore()
        result = page.check_button_save_on_page()
        assert result

    @allure.title("Тест на подсвечивание поля Пароль при клике по кнопке показать/скрыть")
    def test_pass_click_light(self, driver):
        page = RecoveryPasswordPage(driver)
        page.click_on_visible_password_eye()
        result = page.check_field_is_active()
        assert result
