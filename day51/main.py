import time

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException

import config

ISP_NAME = "Internet Provider"
MIN_DOWNLOAD_SPEED = 300
MIN_UPLOAD_SPEED = 30
SPEEDTEST_URL = "https://www.speedtest.net/"
TWITTER_LOGIN_URL = "https://twitter.com/login/"


def test_speed():
    driver.get(url=SPEEDTEST_URL)
    time.sleep(2)

    driver.find_element_by_id("_evidon-banner-acceptbutton").click()
    time.sleep(2)

    driver.find_element_by_class_name("js-start-test").click()
    time.sleep(80)

    try:
        driver.find_element_by_link_text("Back to test results").click()
    except NoSuchElementException:
        pass
    time.sleep(2)

    ping_speed = driver.find_element_by_class_name("ping-speed").text
    dl_speed = driver.find_element_by_class_name("download-speed").text
    ul_speed = driver.find_element_by_class_name("upload-speed").text

    return ping_speed, dl_speed, ul_speed, driver.current_url


def twitter_login():
    driver.get(url=TWITTER_LOGIN_URL)
    time.sleep(2)
    driver.find_element_by_name("session[username_or_email]").send_keys(config.TWITTER_EMAIL)
    driver.find_element_by_name("session[password]").send_keys(config.TWITTER_PASS)
    driver.find_element_by_name("session[password]").submit()


def send_tweet(ping_speed, dl_speed, ul_speed, url):
    twitter_login()
    time.sleep(2)
    try:
        entry_field = driver.find_element_by_class_name("public-DraftStyleDefault-block")
    except NoSuchElementException:
        print("It was not possible to send a tweet. Make sure the Twitter credentials have been set up properly.")
    else:
        time.sleep(2)
        message = f"Hey {ISP_NAME}, why is my ping {ping_speed}ms and internet speed {dl_speed}Mbps down & " \
                  f"{ul_speed}Mbps up when I pay for {MIN_DOWNLOAD_SPEED}Mbps down & {MIN_UPLOAD_SPEED}Mbps up? {url}"
        entry_field.send_keys(message)
        driver.find_element_by_xpath('//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[2]'
                                     '/div/div[2]/div[1]/div/div/div/div[2]/div[4]/div/div/div[2]/div[3]').click()
        time.sleep(10)


driver = webdriver.Chrome()

ping, dl_raw, ul_raw, result_url = test_speed()

below_threshold = False
try:
    download_speed = float(dl_raw)
except ValueError as ex:
    download_speed = 0
    print(ex)
else:
    if download_speed < MIN_DOWNLOAD_SPEED:
        below_threshold = True

try:
    upload_speed = float(ul_raw)
except ValueError as ex:
    upload_speed = 0
    print(ex)
else:
    if upload_speed < MIN_UPLOAD_SPEED:
        below_threshold = True

if below_threshold:
    send_tweet(ping, download_speed, upload_speed, result_url)
else:
    print(f"Ping: {ping}\n"
          f"Download speed: {download_speed}Mbps (guaranteed: {MIN_DOWNLOAD_SPEED}Mbps)\n"
          f"Upload speed: {upload_speed}Mbps (guaranteed: {MIN_UPLOAD_SPEED}Mbps)")

driver.close()
