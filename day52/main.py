import time
import random

from selenium import webdriver

import config

SOURCE_ACCOUNT = "chefsteps"
INSTAGRAM_URL = "https://www.instagram.com/"


def instagram_login():
    driver.get(url=INSTAGRAM_URL)
    time.sleep(2)

    driver.find_element_by_xpath('/html/body/div[2]/div/div/div/div[2]/button[1]').click()
    time.sleep(1)

    driver.find_element_by_xpath('//*[@id="loginForm"]/div/div[1]/div/label/input').send_keys(config.INSTAGRAM_EMAIL)
    driver.find_element_by_xpath('//*[@id="loginForm"]/div/div[2]/div/label/input').send_keys(config.INSTAGRAM_PASS)
    driver.find_element_by_xpath('//*[@id="loginForm"]/div/div[2]/div/label/input').submit()


def follow_accounts():
    driver.get(url=INSTAGRAM_URL + SOURCE_ACCOUNT)
    time.sleep(1)

    driver.find_element_by_xpath('//*[@id="react-root"]/section/main/div/header/section/ul/li[2]/a').click()
    time.sleep(1)

    followers_panel = driver.find_element_by_xpath('/html/body/div[5]/div/div/div[2]')
    time.sleep(1)
    prev_follower = None
    while True:
        followers = followers_panel.find_elements_by_tag_name("button")
        if followers[len(followers) - 1] == prev_follower:
            break
        prev_follower = followers[len(followers) - 1]
        for button in followers:
            if button.text == "Follow":
                time.sleep(random.randrange(3, 10))
                button.click()

        driver.execute_script('arguments[0].scrollTop = arguments[0].scrollHeight', followers_panel)
        time.sleep(1)
    print("Instagram login failed or bot has reached the end of the followers list.")
    print("Make sure the login credentials have been set up properly or that the bot has not been blocked.")


driver = webdriver.Chrome()

instagram_login()
time.sleep(6)
follow_accounts()

driver.close()
