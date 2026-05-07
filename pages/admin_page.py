from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.side_menu_component import SideMenuComponent


class AdminPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.side_menu = SideMenuComponent(driver)

    def get_all_usernames(self):
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//div[@class='oxd-table-body']")
            )
        )

        users = self.driver.find_elements(
            By.XPATH,
            "//div[@role='row']/div[2]"
        )

        usernames = []

        for user in users:
            usernames.append(user.text)

        return usernames

    def verify_user_exists(self, expected_user):
        usernames = self.get_all_usernames()

        for user in usernames:
            if user == expected_user:
                return True
        return False