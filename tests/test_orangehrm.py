from selenium import webdriver
from pages.login_page import LoginPage


def test_orangehrm_workflow():

    driver = webdriver.Chrome()
    driver.maximize_window()

    # Login Page
    login_page = LoginPage(driver)
    login_page.load()

    dashboard = login_page.login("Admin", "admin123")

    # Exercise 1 & 2 Verification
    assert "dashboard" in driver.current_url.lower()

    # Exercise 3 - PIM Navigation
    pim_page = dashboard.open_pim()
    personal_page = pim_page.viewEmployeeDetails("Any")

    assert personal_page.get_page_title() == "Personal Details"

    # Exercise 4 & 5 - Admin + Sidebar + User Validation
    admin_page = dashboard.open_admin()

    usernames = admin_page.get_all_usernames()
    print("Available Users:", usernames)

    user_exists = admin_page.verify_user_exists("Admin")
    print("User Exists:", user_exists)

    assert user_exists is True

    driver.quit()