from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.pim_page import PIMPage
from pages.admin_page import AdminPage
from pages.leave_page import LeavePage


class DashboardPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

        self.pim_menu = (By.XPATH, "//span[normalize-space()='PIM']")
        self.admin_menu = (By.XPATH, "//span[normalize-space()='Admin']")
        self.leave_menu = (By.XPATH, "//span[normalize-space()='Leave']")

    def open_pim(self):

        pim = self.wait.until(
            EC.element_to_be_clickable(self.pim_menu)
        )

        self.driver.execute_script(
            "arguments[0].click();",
            pim
        )

        return PIMPage(self.driver)

    def open_admin(self):

        admin = self.wait.until(
            EC.element_to_be_clickable(self.admin_menu)
        )

        self.driver.execute_script(
            "arguments[0].click();",
            admin
        )

        return AdminPage(self.driver)

    def open_leave(self):

        leave = self.wait.until(
            EC.element_to_be_clickable(self.leave_menu)
        )

        self.driver.execute_script(
            "arguments[0].click();",
            leave
        )

        return LeavePage(self.driver)