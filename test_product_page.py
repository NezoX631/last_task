import pytest
from pages.product_page import ProductPage

link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=newYear2019"

def test_guest_can_add_product_to_basket(browser):
    # Открываем страницу товара
    page = ProductPage(browser, link)
    page.open()

    # Сохраняем название и цену товара до добавления
    product_name = page.get_product_name()
    product_price = page.get_product_price()

    # Добавляем товар в корзину
    page.add_to_basket()

    # Решаем математическое выражение и получаем код
    page.solve_quiz_and_get_code()

    # Проверяем название товара в сообщении
    message_name = page.get_basket_add_message()
    assert product_name == message_name, \
        f"Название товара в сообщении ('{message_name}') не совпадает с '{product_name}'"

    # Проверяем стоимость корзины
    basket_total = page.get_basket_total_message()
    assert product_price == basket_total, \
        f"Цена в корзине ('{basket_total}') не совпадает с ценой товара ('{product_price}')"