import allure
import pytest
from pages import MainPage, FeedPage
from locators import FeedPageLocators
import urls

@allure.feature("Раздел «Лента заказов»")
class TestOrder:
    @pytest.mark.parametrize("counter_name, counter_locator", [
        ("total", FeedPageLocators.TOTAL_COUNTER),
        ("today", FeedPageLocators.TODAY_COUNTER)
    ])
    def test_order_creation_impacts_counters_and_feed(self, authenticated_driver, counter_name, counter_locator):
        allure.dynamic.title(f"Проверка влияния создания заказа на счётчик «{counter_name}» и отображение в ленте")
        main_page = MainPage(authenticated_driver)
        feed_page = FeedPage(authenticated_driver)

        feed_url = f"{urls.MAIN_PAGE_URL}feed"
        authenticated_driver.get(feed_url)
        before_value = feed_page.get_counter_value(counter_locator)

        authenticated_driver.get(urls.MAIN_PAGE_URL)
        raw_order_id = main_page.create_order()
        order_id = ''.join(filter(str.isdigit, raw_order_id))
        order_id = str(int(order_id))

        authenticated_driver.get(feed_url)
        assert feed_page.is_order_in_work(order_id), f"Заказ {order_id} не появился в работе"
        assert feed_page.wait_order_to_be_done(order_id), f"Заказ {order_id} не перешел в 'Готово'"

        after_value = feed_page.wait_counter_increased(counter_locator, before_value, timeout=15)
        assert after_value > before_value

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_number_appears_in_work(self, authenticated_driver):
        main_page = MainPage(authenticated_driver)
        feed_page = FeedPage(authenticated_driver)

        authenticated_driver.get(urls.MAIN_PAGE_URL)
        raw_order_id = main_page.create_order()
        order_id = ''.join(filter(str.isdigit, raw_order_id))
        order_id = str(int(order_id))

        authenticated_driver.get(f"{urls.MAIN_PAGE_URL}feed")
        assert feed_page.is_order_in_work(order_id), \
            f"Заказ {order_id} не появился в разделе 'В работе'"
        