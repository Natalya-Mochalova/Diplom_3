import allure
from locators.locators import OrderPageLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):
    @allure.step("Нажать на Ленту заказов и на Заказ")
    def click_on_order_in_order_feed(self):
        self.click_on_element(OrderPageLocators.ORDER)

    @allure.step("Проверяем открытие окна с деталями заказа")
    def check_modal_window_with_order_details_opened(self):
        if self.find_element_visibility_with_waiting(OrderPageLocators.ORDER_DETAILS):
            return True

    @allure.step("Проверяем, что номер заказа есть в Истории заказов и в Ленте заказов")
    def check_order_number_in_list(self, number):
        orders = self.find_all_elements_with_waiting(OrderPageLocators.ORDERS_IN_HISTORY)
        for order in orders:
            if number in order.text:
                return True
            else:
                return False

    @allure.step("Проеряем, что номер заказа есть в разделе В работе")
    def check_order_number_in_progress(self, number):
        self.wait_until_invisibility_element(OrderPageLocators.TITLE_ALL_ORDERS_ARE_READY)
        order_locator = self.concat_locator_and_number(OrderPageLocators.ORDER_LIST, number)
        if self.find_element_visibility_with_waiting(order_locator):
            return True
        else:
            return False

    @allure.step("Получаем количество заказов за всё время")
    def get_number_of_orders_all_time(self):
        number = self.get_text_from_element(OrderPageLocators.ALL_TIME_COUNTER_BEFORE)
        return number

    @allure.step("Получаем количество заказов за всё время после создания нового")
    def get_number_of_all_orders_after_create_new_order(self, number):
        old_locator = self.concat_locator_and_number(OrderPageLocators.ALL_TIME_COUNTER_FIND, number)
        self.wait_until_invisibility_element(old_locator)
        number = self.get_number_of_orders_today()
        return number

    @allure.step("Получаем количество заказов за сегодня")
    def get_number_of_orders_today(self):
        number = self.get_text_from_element(OrderPageLocators.TODAY_COUNTER_BEFORE)
        return number

    @allure.step("Получаем количество заказов за сегодня после создания нового")
    def get_number_of_orders_after_create_new_order(self, number):
        old_locator = self.concat_locator_and_number(OrderPageLocators.TODAY_COUNTER_FIND, number)
        self.wait_until_invisibility_element(old_locator)
        number = self.get_number_of_orders_today()
        return number
    
