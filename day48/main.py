import time

from selenium import webdriver

PAGE_URL = "http://orteil.dashnet.org/experiments/cookie/"
TIMEOUT = 300
CHECK_INTERVAL = 5


def buy_upgrade():
    cookies_raw = driver.find_element_by_id("money").text
    cookie_count = int(cookies_raw.replace(",", ""))

    raw_prices = driver.find_elements_by_css_selector("#store b")
    prices = [int(price.text.split("-")[1].strip().replace(",", "")) for price in raw_prices if price.text != ""]

    store_map = {}
    for n in range(len(prices)):
        store_map[prices[n]] = store_ids[n]

    affordable = {}
    for cost, item_id in store_map.items():
        if cookie_count > cost:
            affordable[cost] = item_id

    driver.find_element_by_id(affordable[max(affordable)]).click()


driver = webdriver.Chrome()
driver.get(PAGE_URL)
cookie = driver.find_element_by_id("cookie")

store_items = driver.find_elements_by_css_selector("#store div")
store_ids = [item.get_attribute("id") for item in store_items]

start_time = time.time()
end_time = start_time + TIMEOUT
check_time = start_time + CHECK_INTERVAL

while time.time() < end_time:
    cookie.click()
    if time.time() > check_time:
        buy_upgrade()
        check_time += CHECK_INTERVAL

cps = driver.find_element_by_id("cps").text
print(f"Exited after {TIMEOUT} seconds with a score of {cps.split(' : ')[1]} cookies per second.")

driver.close()
