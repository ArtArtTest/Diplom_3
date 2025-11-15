from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver import ActionChains
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.actions = ActionChains(driver)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))
  

    def click(self, locator, seconds=3):
        element = WebDriverWait(self.driver, seconds).until(
            lambda driver: self.check_element_clickable_not_overlay(driver, locator)
        )
        element.click()
    
    def check_element_clickable_not_overlay(self, driver, locator):
        element = EC.element_to_be_clickable(locator)(driver)

        if not element:
            return False

        is_obstructed = driver.execute_script("""
                const element = arguments[0];
                const rect = element.getBoundingClientRect();
                const x = rect.left + rect.width / 2;
                const y = rect.top + rect.height / 2;
                const topElement = document.elementFromPoint(x, y);
                return !element.isSameNode(topElement);
            """, element)

        return element if not is_obstructed else False

    def get_text(self, locator):
        return self.find(locator).text

    def is_present(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False

    def drag_and_drop(self, source, target):
        src = self.find(source)
        tgt = self.find(target)
        self.actions.drag_and_drop(src, tgt).perform()
    
    
    def wait_for_clickable(self, locator, timeout=10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    def is_clickable(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))
            return True
        except TimeoutException:
            return False
        
    def wait_for_text_to_change(self, locator, initial_text, timeout=30):
        def _text_changed(_):
            current = self.get_text(locator)
            return current != initial_text and current.strip() != ""
        WebDriverWait(self.driver, timeout).until(_text_changed)
