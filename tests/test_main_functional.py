import allure
import pytest
from pages import MainPage, ModalPage
from locators import MainPageLocators
import urls

@allure.feature("Проверка основной функциональности")
class TestStellarBurgers:

    @allure.title("Переход по клику на «Конструктор»")
    def test_click_constructor_navigates_to_main(self, driver):
        page = MainPage(driver)
        page.navigate_to_main()
        page.click_order_feed()
        page.click_constructor()
        assert driver.current_url == urls.MAIN_PAGE_URL

    @allure.title("Переход по клику на раздел «Лента заказов»")
    def test_click_order_feed(self, driver):
        page = MainPage(driver)
        page.navigate_to_main()
        page.click_order_feed()
        assert urls.FEED_PATH in driver.current_url

    @pytest.mark.parametrize(
        "ingredient_type, tab_method, counter_method, ingredient_locator, delta",
        [
            ("bun", "go_to_buns_tab", "get_bun_counter_value", MainPageLocators.BUN_INGREDIENT, 2),
            ("sauce", "go_to_sauces_tab", "get_sauce_counter", MainPageLocators.SAUCE_INGREDIENT, 1),
            ("filling", "click_fillings_tab", "get_filling_counter", MainPageLocators.FILLING_INGREDIENT, 1),
        ]
    )
    def test_ingredient_counter_increases(self, driver, ingredient_type, tab_method, counter_method, ingredient_locator, delta):
        allure.dynamic.title(f"Увеличение счётчика ингредиента ({ingredient_type}) при добавлении в заказ")
        page = MainPage(driver)
        page.navigate_to_main()

        getattr(page, tab_method)()
        page.scroll_to_element(ingredient_locator)

        private_counter_func = getattr(page, f"_{counter_method}")
        page.wait.until(lambda d: private_counter_func().isdigit())
        initial_count = int(private_counter_func())

        page.drag_and_drop_sele(ingredient_locator, MainPageLocators.BASKET_AREA)

        page.wait.until(lambda d: int(private_counter_func()) > initial_count)
        new_count = int(private_counter_func())

        actual_increase = new_count - initial_count
        assert actual_increase == delta, (
            f"Счётчик {ingredient_type} увеличился на {actual_increase}, "
            f"ожидалось увеличение на {delta}. Было: {initial_count}, стало: {new_count}"
        )

    @pytest.mark.parametrize(
        "ingredient_type, method_name",
        [
            ("bun", "click_ingredient"),
            ("sauce", "click_sauce_ingredient"),
            ("filling", "click_filling_ingredient"),
        ]
    )
    def test_ingredient_modal_opens(self, driver, ingredient_type, method_name):
        page = MainPage(driver)
        page.navigate_to_main()
        ingredient_name = getattr(page, method_name)()

        allure.dynamic.title(f"Открытие модального окна ингредиента «{ingredient_name}» с проверкой названия")

        modal = ModalPage(driver)
        assert modal.is_modal_open(), f"Модальное окно для {ingredient_type} не открылось"

        modal_name = modal.get_modal_ingredient_name()
        assert modal_name == ingredient_name, f"Название в модалке '{modal_name}' не совпадает с '{ingredient_name}'"

        assert modal.close_modal(), f"Модальное окно для {ingredient_type} не закрылось"
        