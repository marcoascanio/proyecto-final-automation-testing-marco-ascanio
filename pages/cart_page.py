from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):

    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")

    def get_product_names(self):
        products = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [product.text for product in products]