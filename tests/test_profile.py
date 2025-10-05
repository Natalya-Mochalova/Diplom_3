import allure
from data import UserData
from pages.profile_page import ProfilePage


class TestProfile:
    @allure.title("Тест на успешный переход на страницу Личного кабинета по кнопке Личный Кабинет")
    def test_recover_pass_button(self, register_new_user, driver):
        user_data = register_new_user
        page = ProfilePage(driver)
        page.personal_account_login(user_data.get("email"), user_data.get("password"))
        page.go_to_personal_account()
        actual_result = page.get_login_field_value()
        assert user_data.get("email") in actual_result

    @allure.title("Тест на успешный переход на страницу Истории заказов")
    def test_orders_history(self, register_new_user, driver):
        user_data = register_new_user
        page = ProfilePage(driver)
        page.personal_account_login(user_data.get("email"), user_data.get("password"))
        page.go_to_personal_account()
        page.go_to_order_history()
        actual_result = page.get_current_url()
        assert UserData.URL_ORDER_HISTORY in actual_result

    @allure.title("Тест на успешный выход из аккаунта")
    def test_acc_exit(self, register_new_user, driver):
        user_data = register_new_user
        page = ProfilePage(driver)
        page.personal_account_login(user_data.get("email"), user_data.get("password"))
        page.go_to_personal_account()
        page.click_on_exit_button()
        assert page.check_login_button()
