from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.main_page_locators import (
    CONSTRUCTOR_LINK,
    ORDER_FEED_LINK,
    LOGIN_BUTTON_MAIN,
    BUN_ITEM,
    TOP_BUN_TARGET,
    BOTTOM_BUN_TARGET,
    MODAL_CLOSE,
    BUN_COUNTER,
    ORDER_BUTTON,
    ORDER_MODAL_NUMBER
)
from selenium.webdriver.common.by import By

class MainPage(BasePage):

    def wait_for_app_ready(self, timeout=30):
        self.wait_for_clickable(ORDER_FEED_LINK)

    def wait_for_close_ready(self, timeout=30):
        self.wait_for_clickable(MODAL_CLOSE)

    def go_to_constructor(self):
        self.click(CONSTRUCTOR_LINK)

    def go_to_order_feed(self):
        self.click(ORDER_FEED_LINK)

    def go_to_login(self):
        self.click(LOGIN_BUTTON_MAIN)

    def click_bun_ingredient(self):
        self.click(BUN_ITEM)

    def close_modal(self):
        try:
            self.click(MODAL_CLOSE)
        except Exception:
            element = self.find(MODAL_CLOSE)
            self.driver.execute_script("arguments[0].click();", element)

    def get_bun_counter(self):
        counter_text = self.get_text(BUN_COUNTER)
        return int(counter_text) if counter_text.isdigit() else 0
    
    def is_modal_closed(self):
        return not self.is_clickable(MODAL_CLOSE)

    def drag_bun_to_top(self):
        self.drag_and_drop(BUN_ITEM, TOP_BUN_TARGET)

    def drag_bun_to_bottom(self):
        self.drag_and_drop(BUN_ITEM, BOTTOM_BUN_TARGET)

    def click_order_button(self):
        self.click(ORDER_BUTTON)

    def is_order_modal_visible(self):
        return self.is_present(ORDER_MODAL_NUMBER)
    
    def order_changed(self):
        self.wait_for_text_to_change(ORDER_MODAL_NUMBER, '9999')
    
    
    def get_order_number(self):
        return self.get_text(ORDER_MODAL_NUMBER)
    