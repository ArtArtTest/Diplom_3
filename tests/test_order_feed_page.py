import pytest
import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage
from data.common import URLs
import time


@allure.title("После оформления заказа счЕтчик Выполнено за всё время увеличивается")
def test_total_orders_increments_after_order(driver, registered_user):
    driver.get(URLs.HOME_PAGE)
    main = MainPage(driver)
    feed = OrderFeedPage(driver)

    main.wait_for_app_ready()

    main.go_to_login()
    login_page = LoginPage(driver)
    login_page.login(registered_user["email"], registered_user["password"])

    main.go_to_order_feed()
    initial_number = feed.get_total_orders()

    main.go_to_constructor()
    main.drag_bun_to_top()
    main.click_order_button()

    main.wait_for_close_ready()
    main.order_changed()
    main.close_modal()

    main.wait_for_app_ready()
    
    main.go_to_order_feed()
    assert feed.get_total_orders() > initial_number


@allure.title("После оформления заказа счетчик Выполнено за сегодня увеличивается")
def test_today_orders_increments_after_order(driver, registered_user):
    driver.get(URLs.HOME_PAGE)
    main = MainPage(driver)
    feed = OrderFeedPage(driver)

    main.wait_for_app_ready()

    main.go_to_login()
    login_page = LoginPage(driver)
    login_page.login(registered_user["email"], registered_user["password"])

    main.go_to_order_feed()
    initial_number = feed.get_today_orders()    

    main.go_to_constructor()
    main.drag_bun_to_top()
    main.click_order_button()

    main.wait_for_close_ready()
    main.order_changed()
    main.close_modal()

    main.wait_for_app_ready()
    
    main.go_to_order_feed()
    assert feed.get_today_orders() > initial_number


@allure.title("Номер заказа появляется в разделе В работе")
def test_order_number_appears_in_progress_section(driver, registered_user):
    driver.get(URLs.HOME_PAGE)
    main = MainPage(driver)
    feed = OrderFeedPage(driver)

    main.wait_for_app_ready()

    main.go_to_login()
    login_page = LoginPage(driver)
    login_page.login(registered_user["email"], registered_user["password"])

    main.drag_bun_to_top()
    main.click_order_button()

    main.wait_for_close_ready()
    main.order_changed()
    order_number = int(main.get_order_number())

    main.close_modal()

    main.wait_for_app_ready()
    
    main.go_to_order_feed()

    feed.order_added()
    in_progress_numbers = feed.get_in_progress_order_numbers()
    
    assert order_number in in_progress_numbers, (
        f"Номер заказа {order_number} не найден в разделе 'В работе'. "
        f"Текущие заказы: {in_progress_numbers}"
    )