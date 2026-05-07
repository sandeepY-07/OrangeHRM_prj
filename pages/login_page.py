from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.dashboard_page import DashboardPage


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

        self.username_input = (By.NAME, "username")
        self.password_input = (By.NAME, "password")
        self.login_button = (By.XPATH, "//button[@type='submit']")

    def load(self):
        self.driver.get(
            "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
        )

    def login(self, username, password):

        self.wait.until(
            EC.visibility_of_element_located(self.username_input)
        ).send_keys(username)

        self.driver.find_element(*self.password_input).send_keys(password)

        self.driver.find_element(*self.login_button).click()

        # Wait for dashboard menu to appear
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//span[text()='PIM']")
            )
        )

        return DashboardPage(self.driver)