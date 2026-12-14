from conftest import driver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.homepage import HomePage
from pages.product import ProductPage


def test_open_s6(driver):
    home_page = HomePage(driver)
    home_page.open()
    home_page.click_galaxy_s6()
    product_page = ProductPage(driver)
    product_page.check_title_is('Samsung galaxy s6')


def test_open_s6_price(driver):
    driver.get('https://www.demoblaze.com/')
    galaxy_s6_card = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable(
            (By.XPATH, '//*[@id="tbodyid"]/div[1]/div/div/h4/a')
        )
    )
    galaxy_s6_card.click()
    price_s6 = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, '//*[@id="tbodyid"]/h3')
        )
    )
    assert price_s6.text == '$360 *includes tax'


def test_two_monitors(driver):
    home_page = HomePage(driver)
    home_page.open()
    #driver.get('https://www.demoblaze.com/')
    home_page.click_monitor()
    #monitors = WebDriverWait(driver, 15).until(
    #    EC.element_to_be_clickable(
    #        (By.XPATH, '//*[@id="itemc" and text()="Monitors"]')
    #    )
    #)
    #monitors.click()
    home_page.check_product_count(2)
    #WebDriverWait(driver, 15).until(
    #    lambda driver: len(
    #        driver.find_elements(By.CSS_SELECTOR, '#tbodyid .col-lg-4')
    #    ) == 2
    #)
    #monitors_list = driver.find_elements(
    #    By.CSS_SELECTOR, '#tbodyid .col-lg-4'
    #)
    #assert len(monitors_list) == 2