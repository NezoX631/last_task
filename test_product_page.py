import pytest
from pages.product_page import ProductPage

link = "http://selenium1py.pythonanywhere.com/catalogue/the-shellcoders-handbook_209/?promo=newYear"

def test_guest_can_add_product_to_basket(browser):
    # 1. Открываем страницу товара
    page = ProductPage(browser, link)
    page.open()

    # 2. Нажимаем на кнопку "Добавить в корзину"
    page.add_to_basket()

    # 3. Решаем математическое выражение и получаем код
    page.solve_quiz_and_get_code()

    # 4. Проверяем сообщение о добавлении товара
    product_name = page.get_product_name()
    message_name = page.get_basket_add_message()
    assert product_name == message_name, \
        f"Название товара в сообщении ('{message_name}') не совпадает с '{product_name}'"

    # 5. Проверяем стоимость корзины
    product_price = page.get_product_price()
    basket_total = page.get_basket_total_message()
    assert product_price == basket_total, \
        f"Цена в корзине ('{basket_total}') не совпадает с ценой товара ('{product_price}')"