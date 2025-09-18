# this module contains the booking filtration class
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By

class BookingFiltration:
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def apply_star_rating(self, *star_values):
        star_filtration_box = self.driver.find_element(By.CSS_SELECTOR,
                                 'div[data-filters-group="class"]')
        star_child_elements = star_filtration_box.find_elements(By.CSS_SELECTOR,
                                                                "*")
        print(len(star_child_elements), star_values)

        for star_value in star_values:
            for star_element in star_child_elements:
                # print(star_element.get_attribute('innerHTML'),'\n')
                if str(star_element.get_attribute('innerHTML')).strip() == f'{star_value} stars':
                    print(star_element.text, "this was executed")
                    star_element.click()

    def apply_sorting(self, sorting_value):
        sorting_box = self.driver.find_element(By.CSS_SELECTOR,
                                               'button[data-testid="sorters-dropdown-trigger"]')
        sorting_box.click()
        
        sorting_options = self.driver.find_element(By.CSS_SELECTOR,
                                               'div[data-testid="sorters-dropdown"]').find_elements(By.CSS_SELECTOR,
                                                                                                               'button[role="option"]')
        for option in sorting_options:
            print(option.get_attribute('aria-label'), "this was executed")
            if option.get_attribute('aria-label') == sorting_value:
                option.click()
                break   