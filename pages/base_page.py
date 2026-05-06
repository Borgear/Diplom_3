from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url): # Перейти по URL
        self.driver.get(url)

    def get_current_url(self): # Возвращает текущий URL страницы
        return self.driver.current_url

    def refresh_page(self): # Обновить страницу
        self.driver.refresh()

    def execute_script(self, script, *args): # Выполнить JS на странице 
        return self.driver.execute_script(script, *args)

    def find_element(self, locator): # Найти элемент
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_element(self, locator): # Кликнуть по элементу 
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def get_text(self, locator): # Получает текст видимого элемента.
        return self.find_element(locator).text

    def wait_for_text_to_change(self, locator, old_text): # Ожидает, пока текст элемента изменится с указанного старого значения
        return self.wait.until(lambda d: d.find_element(*locator).text != old_text)

    def wait_for_presence(self, locator, timeout=None): # Ожидает, пока элемент появится в DOM
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.presence_of_element_located(locator))

    def wait_for_visibility(self, locator, timeout=None): # Ожидает, пока элемент станет видимым на странице.
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.visibility_of_element_located(locator))

    def wait_for_condition(self, condition, timeout=None): # Ожидает выполнения произвольного условия
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(condition)

    def is_displayed(self, locator): # Проверяет, отображается ли элемент на странице.
        return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()

    def is_not_displayed(self, locator): # Проверяет, что элемент не отображается на странице
        return self.wait.until(EC.invisibility_of_element_located(locator))
    
    def wait_for_element_text(self, locator, text, timeout=None): # Ожидает, пока текст в элементе не станет равным заданному
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.text_to_be_present_in_element(locator, text))
    