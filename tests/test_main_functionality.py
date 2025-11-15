import pytest
import allure
from pages.main_page import MainPage
from data.common import URLs
import time


@allure.title("Переход по клику в Конструктор")
def test_navigate_to_constructor(driver):
    driver.get(URLs.HOME_PAGE)
    main = MainPage(driver)

    main.wait_for_app_ready()
    main.go_to_constructor()
    assert driver.current_url == URLs.HOME_PAGE


@allure.title("Переход по клику В Ленту Заказов")
def test_navigate_to_order_feed(driver):
    driver.get(URLs.HOME_PAGE)
    main = MainPage(driver)

    main.wait_for_app_ready()
    main.go_to_order_feed()
    assert driver.current_url == URLs.ORDER_FEED_PAGE


@allure.title("После клика по ингредиенту появляется модальное окно с деталями")
def test_ingredient_modal_opens(driver):
    driver.get(URLs.HOME_PAGE)
    main = MainPage(driver)

    main.wait_for_app_ready()
    main.click_bun_ingredient()
    assert main.is_order_modal_visible(), "Модальное окно не открылось"

    main.wait_for_close_ready()
    main.close_modal()


@allure.title("Закрытие модального окна по крестику")
def test_close_modal_by_cross(driver):
    driver.get(URLs.HOME_PAGE)
    main = MainPage(driver)
    main.wait_for_app_ready()
    main.click_bun_ingredient()

    main.wait_for_close_ready()
    main.close_modal()

    assert main.is_modal_closed(), "Модальное окно не закрылось"


@allure.title("Счетчик ингредиента увеличивается при добавлении в заказ")
def test_ingredient_counter_increases(driver):
    driver.get(URLs.HOME_PAGE)
    main = MainPage(driver)
    
    main.wait_for_app_ready()

    main.drag_bun_to_top()
    main.drag_bun_to_bottom()

    counter = main.get_bun_counter()
    assert counter == 2, f"Ожидался счётчик = 2, получено: {counter}"