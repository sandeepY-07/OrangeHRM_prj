from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.personal_details_page import PersonalDetailsPage


class PIMPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def viewEmployeeDetails(self, name):

        # Wait for employee table
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//div[@class='oxd-table-body']")
            )
        )

        # Get actual employee rows only
        employees = self.driver.find_elements(
            By.XPATH,
            "//div[@class='oxd-table-body']//div[@role='row']"
        )

        # Click first employee row
        if len(employees) > 0:

            self.driver.execute_script(
                "arguments[0].click();",
                employees[0]
            )

            return PersonalDetailsPage(self.driver)

        raise Exception("No employee rows found")