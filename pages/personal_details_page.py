from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PersonalDetailsPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def get_page_title(self):

        # Wait until Personal Details page opens
        self.wait.until(
            EC.url_contains("viewPersonalDetails")
        )

        title = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//h6[contains(normalize-space(),'Personal Details')]"
                )
            )
        )

        return title.text