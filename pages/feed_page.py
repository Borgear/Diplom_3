import allure
from selenium.webdriver.common.by import By
from locators import FeedPageLocators
from .base_page import BasePage
import urls

class FeedPage(BasePage):

    @allure.step("Перейти на страницу ленты заказов")
    def navigate_to_feed(self):
        self.open(f"{urls.MAIN_PAGE_URL}feed")

    @allure.step("Получить числовое значение счетчика")
    def get_counter_value(self, locator):
        self.wait.until(lambda d: d.find_element(*locator).text.isdigit() and d.find_element(*locator).text != "0")
        return int(self.get_text(locator))

    @allure.step("Дождаться увеличения счетчика")
    def wait_counter_increased(self, locator, initial_value, timeout=15):
        def value_increased(driver):
            current = int(driver.find_element(*locator).text)
            return current > initial_value
        self.wait_for_condition(value_increased, timeout)
        return int(self.get_text(locator))

    @allure.step("Проверить появление заказа в разделе 'В работе'")
    def is_order_in_work(self, order_id):
        clean_id = str(int(order_id)) if order_id.isdigit() else order_id
        xpath = FeedPageLocators.ORDER_IN_WORK_TEMPLATE.format(order_id=clean_id)
        return self.wait_for_presence((By.XPATH, xpath), timeout=20)

    @allure.step("Дождаться перехода заказа в статус 'Готов'")
    def wait_order_to_be_done(self, order_id):
        clean_id = str(int(order_id)) if order_id.isdigit() else order_id
        xpath = FeedPageLocators.ORDER_DONE_TEMPLATE.format(order_id=clean_id)
        return self.wait_for_presence((By.XPATH, xpath), timeout=20)