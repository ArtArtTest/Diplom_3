from pages.base_page import BasePage
from locators.order_feed_page_locators import TOTAL_ORDERS, TODAY_ORDERS, ORDERS_IN_PROGRESS

class OrderFeedPage(BasePage):
    def get_total_orders(self):
        return int(self.get_text(TOTAL_ORDERS))

    def get_today_orders(self):
        return int(self.get_text(TODAY_ORDERS))

    def get_in_progress_order_numbers(self):
        elements = self.driver.find_elements(*ORDERS_IN_PROGRESS)
        return [int(el.text) for el in elements if el.text.isdigit()]
    
    def wait_for_app_ready(self, timeout=15):
        self.clickable(ORDERS_IN_PROGRESS)
    
    def order_added(self):
        self.wait_for_text_to_change(ORDERS_IN_PROGRESS, 'Все текущие заказы готовы!')