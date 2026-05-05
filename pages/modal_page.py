import allure
from .base_page import BasePage
from locators import IngredientModalLocators

class ModalPage(BasePage):

    @allure.step("Проверить отображение модального окна")
    def is_modal_open(self):
        return self.is_displayed(IngredientModalLocators.MODAL_TITLE)

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.click_element(IngredientModalLocators.CLOSE_MODAL)
        return self.is_not_displayed(IngredientModalLocators.MODAL_TITLE)

    @allure.step("Получить название ингредиента в модальном окне")
    def get_modal_ingredient_name(self):
        return self.get_text(IngredientModalLocators.INGREDIENT_NAME_IN_MODAL)
    