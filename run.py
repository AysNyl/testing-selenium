import time
from booking.booking import Booking


inst = Booking()
inst.land_first_page()

# inst.change_currency(currency="USD")

try:
    inst.pop_up()
except:
    pass

inst.select_destination(destination='Switzerland')
inst.select_dates(checkin="2025-08-01", 
                 checkout="2025-08-05")
inst.click_search()
time.sleep(1)

try:
    inst.pop_up()
except:
    pass

inst.apply_filtrations()
time.sleep(10)