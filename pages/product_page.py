from .base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductPage(BasePage):
    def add_to_basket(self):
        """Нажимает кнопку добавления в корзину."""
        button = self.browser.find_element(By.CSS_SELECTOR, ".btn-add-to-basket")
        button.click()
    
    def get_product_name(self):
        """Возвращает название товара со страницы."""
        name = self.browser.find_element(By.CSS_SELECTOR, ".product_main h1").text
        return name
    
    def get_product_price(self):
        """Возвращает цену товара со страницы."""
        price_element = WebDriverWait(self.browser, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".product_main .price_color"))
        )
        return price_element.text
    
    def get_basket_add_message(self):
        """Возвращает название товара из сообщения о добавлении."""
        message = WebDriverWait(self.browser, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#messages .alert-success strong"))
        )
        return message.text
    
    def get_basket_total_message(self):
        """Возвращает стоимость корзины из сообщения."""
        total = WebDriverWait(self.browser, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#messages .alert-info strong"))
        )
        return total.text