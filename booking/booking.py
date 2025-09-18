import os
import time
from selenium import webdriver
import booking.contants as botconst
from selenium.webdriver.common.by import By
from booking.booking_filtration import BookingFiltration

class Booking(webdriver.Chrome):
    def __init__(self, driver_path=r'../../Downloads/SelDriver/chromedriver-win64/chromedriver-win64/chromedriver.exe'):
        self.driver_path = driver_path
        os.environ['PATH'] += self.driver_path
        super(Booking, self).__init__()
        self.implicitly_wait(15)
        self.maximize_window()

    def land_first_page(self):
        self.get(botconst.BASE_URL)
        # class=" CurrencyPicker_currency CurrencyPicker_currency--mobile"
        # CurrencyPicker_currency--active

    def change_currency(self, currency=None):
        select_curr = self.find_element(By.CSS_SELECTOR,
                          'span[class="ca2ca5203b"]')
        select_curr.click()
        currencies = self.find_elements(by=By.CSS_SELECTOR, value='div[class*="CurrencyPicker_currency"]')
        print(currencies)
        for item in currencies:
            print(item.text)
            if item.text == currency:
                item.click()
                break

        time.sleep(600)
        # CurrencyPicker_currency--active

        # :rh:
    def select_destination(self, destination):
        search_field = self.find_element(by=By.ID, value=":rh:")
        time.sleep(1)
        search_field.clear()
        search_field.send_keys(destination)
        time.sleep(1)
        autocomplete = self.find_element(by=By.ID, value="autocomplete-result-0")
        autocomplete.click()
        time.sleep(2)

    def select_dates(self, checkin, checkout):
        search_field = self.find_element(by=By.CSS_SELECTOR, value=f'span[data-date="{checkin}"]')
        search_field.click()

        search_field = self.find_element(by=By.CSS_SELECTOR, value=f'span[data-date="{checkout}"]')
        search_field.click()
        time.sleep(2)

    def pop_up(self):
        popup = self.find_element(by=By.CSS_SELECTOR, value='button[aria-label="Dismiss sign-in info."]')
        print('popup detected')
        popup.click()

    def click_search(self):
        search = self.find_element(by=By.CSS_SELECTOR, value='button[class*="a9d40b8d51"')
        search.click()

    def apply_filtrations(self):
        filtration = BookingFiltration(driver=self)
        filtration.apply_star_rating(3, 4, 5)
        filtration.apply_sorting(sorting_value="Price (lowest first)")
        time.sleep(5)