from selenium.webdriver.common.by import By

# Навигация
CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
ORDER_FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")
LOGIN_BUTTON_MAIN = (By.XPATH, "//p[text()='Личный Кабинет']")

# Ингредиенты — кликабельные карточки (обёрнуты в div с классом, содержащим 'ingredient')
BUN_ITEM = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']")
SAUCE_ITEM = (By.XPATH, "//p[text()='Соус Spicy-X']")
FILLING_ITEM = (By.XPATH, "//p[text()='Мясо бессмертных моллюсков Protostomia']")

# Целевые зоны для drag-and-drop
TOP_BUN_TARGET = (By.XPATH, "//section[2]//span[contains(text(), 'верх')]")
BOTTOM_BUN_TARGET = (By.XPATH, "//section[2]//span[contains(text(), 'низ')]")


MODAL_WNDOW = (By.XPATH, "//p[text()='Калории,ккал']")
MODAL_CLOSE = (By.XPATH,"//section[contains(@class, 'Modal_modal_opened')]//div[contains(@class, 'container')]//button[contains(@class, 'Modal_modal__close')]",)

# Счётчик у булки
BUN_COUNTER = (By.XPATH, "//a[.//p[text()='Флюоресцентная булка R2-D3']]//div[contains(@class, 'counter')]//p")

# Кнопка заказа
ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

# Номер заказа в модалке
ORDER_MODAL_NUMBER = (By.XPATH, "//div[contains(@class, 'Modal_modal__')]//h2[contains(@class, 'Modal_modal__')]")

# MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")