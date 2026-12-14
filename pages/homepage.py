from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get('https://www.demoblaze.com/')


    def click_galaxy_s6(self):
        galaxy_s6 = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(
                (By.XPATH, '//*[@id="tbodyid"]/div[1]/div/div/h4/a')
            )
        )
        galaxy_s6.click()


    def click_monitor(self):
        monitors = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(
                (By.XPATH, '//*[@id="itemc" and text()="Monitors"]')
            )
        )
        monitors.click()


    def check_product_count(self, expected_count):
        WebDriverWait(self.driver, 15).until(
            lambda driver: len(
                driver.find_elements(By.CSS_SELECTOR, '#tbodyid .col-lg-4')
            ) == expected_count
        )
        monitors_list = self.driver.find_elements(
            By.CSS_SELECTOR, '#tbodyid .col-lg-4'
        )
        assert len(monitors_list) == expected_count
