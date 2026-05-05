from selenium.webdriver.common.by import By

class MainPageLocators:
    # Конструктор – ингредиенты
    BUN_INGREDIENT = (By.XPATH, ".//a[contains(., 'булка')]")
    BUN_COUNTER = (By.XPATH, ".//a[contains(., 'булка')]//p[contains(@class, 'counter_counter__num')]") # Счетчик булки
    SAUCE_INGREDIENT = (By.XPATH, ".//a[contains(., 'Соус')]")
    SAUCE_COUNTER = (By.XPATH, ".//a[contains(., 'Соус')]//p[contains(@class, 'counter_counter__num')]") # Счетчик соуса
    FILLING_INGREDIENT = (By.XPATH, ".//a[contains(., 'Мясо') or contains(., 'начинка') or contains(., 'Филе')]") 
    FILLING_COUNTER = (By.XPATH, ".//a[contains(., 'Мясо') or contains(., 'начинка') or contains(., 'Филе')]//p[contains(@class, 'counter_counter__num')]") # Счетчик начинки
    # Локатор области корзины
    BASKET_AREA = (By.XPATH, "//ul[contains(@class, 'basket')] | //section[contains(@class, 'constructor-section')]")
    # Кнопки навигации
    CONSTRUCTOR_BTN = (By.XPATH, "//p[text()='Конструктор']/parent::a")
    ORDER_FEED_BTN = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")
    # Вкладки
    BUNS_TAB = (By.XPATH, ".//span[text()='Булки']/parent::div")
    SAUCES_TAB = (By.XPATH, ".//span[text()='Соусы']/parent::div")
    FILLINGS_TAB = (By.XPATH, ".//span[text()='Начинки']/parent::div")
    ACTIVE_TAB_TEXT = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]/span")
    # Название ингредиента в карточке
    INGREDIENT_NAME_IN_CARD = (By.XPATH,".//p[contains(@class, 'BurgerIngredient_ingredient__name') or (contains(@class, 'text') and not(contains(@class, 'counter')) and not(contains(@class, 'price')))]")
    # Оформление заказа
    INGREDIENT_BUN = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_ID_READY = (By.XPATH, "//h2[text()!='9999' and contains(@class, 'Modal_modal__title')]")
    CLOSE_MODAL = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

class IngredientModalLocators:
    MODAL_TITLE = (By.XPATH, ".//h2[text()='Детали ингредиента']")
    CLOSE_MODAL = (By.XPATH, ".//button[contains(@class, 'Modal_modal__close')]")
    INGREDIENT_NAME_IN_MODAL = (By.XPATH, "//h2[text()='Детали ингредиента']/following-sibling::p")

class FeedPageLocators:
    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    ORDER_IN_WORK_TEMPLATE = "//p[text()='В работе:']/following-sibling::ul//li[contains(., '{order_id}')]"
    ORDER_DONE_TEMPLATE = "//p[text()='Готовы:']/following-sibling::ul//li[contains(., '{order_id}')]"
