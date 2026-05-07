from selenium.webdriver.common.by import By


class SideMenuComponent:

    def __init__(self, driver):
        self.driver = driver

        self.admin_menu = (By.XPATH, "//span[text()='Admin']")
        self.pim_menu = (By.XPATH, "//span[text()='PIM']")
        self.leave_menu = (By.XPATH, "//span[text()='Leave']")
        self.logout_dropdown = (By.CLASS_NAME, "oxd-userdropdown-tab")
        self.logout_button = (By.XPATH, "//a[text()='Logout']")

    def open_admin(self):
        self.driver.find_element(*self.admin_menu).click()

    def open_pim(self):
        self.driver.find_element(*self.pim_menu).click()

    def open_leave(self):
        self.driver.find_element(*self.leave_menu).click()

    def logout(self):
        self.driver.find_element(*self.logout_dropdown).click()
        self.driver.find_element(*self.logout_button).click()