
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):

    # Localizadores
    PAGE_TITLE = (By.CLASS_NAME, "title")
    PRODUCT = (By.CLASS_NAME, "inventory_item")
    ADD_JACKET = (By.ID, "add-to-cart-sauce-labs-fleece-jacket")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU = (By.ID, "react-burger-menu-btn")
    FILTER = (By.CLASS_NAME, "product_sort_container")

    
    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    
    def get_products(self):
        return self.driver.find_elements(*self.PRODUCT)

    
    def products_are_visible(self):
        return len(self.get_products()) > 0

    
    def menu_is_visible(self):
        return self.find_element(self.MENU).is_displayed()

    
    def filter_is_visible(self):
        return self.find_element(self.FILTER).is_displayed()

    
    def add_jacket_to_cart(self):
        self.click(self.ADD_JACKET)


    def get_cart_count(self):
        return self.get_text(self.CART_BADGE)


    def open_cart(self):
        self.click(self.CART_LINK)

