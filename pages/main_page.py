import allure
from seletools.actions import drag_and_drop
from .base_page import BasePage
from locators import MainPageLocators
import urls

class MainPage(BasePage):
    
    @allure.step("Открыть главную страницу")
    def navigate_to_main(self):
        self.open(urls.MAIN_PAGE_URL)
    
    @allure.step("Записать токены в localStorage через JS")
    def set_tokens(self, access_token, refresh_token):
        self.execute_script(f"""
            window.localStorage.setItem('accessToken', '{access_token}');
            window.localStorage.setItem('refreshToken', '{refresh_token}');
        """)

    @allure.step("Найти элемент и проскроллить страницу до него.")
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Перейти на вкладку 'Булки'")
    def go_to_buns_tab(self):
        self.click_element(MainPageLocators.BUNS_TAB)
        self.wait_for_element_text(MainPageLocators.ACTIVE_TAB_TEXT, "Булки")

    @allure.step("Перейти на вкладку 'Соусы'")
    def go_to_sauces_tab(self):
        self.click_element(MainPageLocators.SAUCES_TAB)
        self.wait_for_element_text(MainPageLocators.ACTIVE_TAB_TEXT, "Соусы")

    @allure.step("Перейти на вкладку 'Начинки'")
    def click_fillings_tab(self):
        self.click_element(MainPageLocators.FILLINGS_TAB)
        self.wait_for_element_text(MainPageLocators.ACTIVE_TAB_TEXT, "Начинки")

    def _get_sauce_counter(self): # Получение счетчика соуса
        return self.get_text(MainPageLocators.SAUCE_COUNTER)

    def _get_filling_counter(self): # Получение счетчика начинки
        return self.get_text(MainPageLocators.FILLING_COUNTER)

    def _get_bun_counter_value(self): # Получение счетчика булки
        return self.get_text(MainPageLocators.BUN_COUNTER)

    @allure.step("Клик на кнопку 'Конструктор'")
    def click_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BTN)

    @allure.step("Клик на 'Лента заказов'")
    def click_order_feed(self):
        self.click_element(MainPageLocators.ORDER_FEED_BTN)

    @allure.step("Клик на булку и получение названия")
    def click_ingredient(self):
        bun = self.find_element(MainPageLocators.BUN_INGREDIENT)
        name = bun.find_element(*MainPageLocators.INGREDIENT_NAME_IN_CARD).text
        self.click_element(MainPageLocators.BUN_INGREDIENT)
        return name

    @allure.step("Клик на соус и получение названия")
    def click_sauce_ingredient(self):
        self.go_to_sauces_tab()
        sauce = self.find_element(MainPageLocators.SAUCE_INGREDIENT)
        name = sauce.find_element(*MainPageLocators.INGREDIENT_NAME_IN_CARD).text
        self.click_element(MainPageLocators.SAUCE_INGREDIENT)
        return name

    @allure.step("Клик на начинку и получение названия")
    def click_filling_ingredient(self):
        self.click_fillings_tab()
        filling = self.find_element(MainPageLocators.FILLING_INGREDIENT)
        name = filling.find_element(*MainPageLocators.INGREDIENT_NAME_IN_CARD).text
        self.click_element(MainPageLocators.FILLING_INGREDIENT)
        return name

    @allure.step("Выполнить Drag-and-Drop через seletools")
    def drag_and_drop_sele(self, source_locator, target_locator):
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        drag_and_drop(self.driver, source, target)

    @allure.step("Создать заказ и получить его номер")
    def create_order(self):
        self.drag_and_drop_sele(MainPageLocators.INGREDIENT_BUN, MainPageLocators.BASKET_AREA)
        self.click_element(MainPageLocators.ORDER_BUTTON)
        self.wait_for_condition(lambda d: d.find_element(*MainPageLocators.ORDER_ID_READY).text not in ["9999", ""])
        order_id = self.get_text(MainPageLocators.ORDER_ID_READY)
        self.click_element(MainPageLocators.CLOSE_MODAL)
        return order_id
    