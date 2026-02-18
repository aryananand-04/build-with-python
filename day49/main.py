import time

from selenium import webdriver

import config

LOGIN_URL = "https://www.linkedin.com/login"
JOBS_URL = "https://www.linkedin.com/jobs/search/?f_LF=f_AL" \
           "&keywords=python%20developer" \
           "&location=London%2C%20England%2C%20United%20Kingdom"


def login():
    driver.get(url=LOGIN_URL)
    time.sleep(2)
    driver.find_element_by_xpath('//*[@id="artdeco-global-alert-container"]/div[1]/section/div/div[2]/button[2]')\
        .click()
    driver.find_element_by_id("username").send_keys(config.LINKEDIN_EMAIL)
    driver.find_element_by_id("password").send_keys(config.LINKEDIN_PASS)
    driver.find_element_by_id("password").submit()


def collect_job_links():
    driver.get(url=JOBS_URL)
    time.sleep(2)
    jobs = driver.find_elements_by_class_name("job-card-container__link")
    links = []
    for job in jobs:
        link = job.get_attribute("href")
        if link.find("www.linkedin.com/jobs/view/") >= 0 and link not in links:
            links.append(link)
    return links


def apply_to_job(link):
    driver.get(url=link)
    time.sleep(2)
    driver.find_element_by_class_name("jobs-apply-button").click()
    time.sleep(1)
    button = driver.find_element_by_css_selector("footer button")
    if button.text == "Submit application":
        driver.find_element_by_class_name("fb-single-line-text__input").send_keys(config.LINKEDIN_PHONE)
        print(f"*** Pretending to click on the \"{button.text}\" button. ***")
    else:
        print(f"One-step application is not possible for this job.")


driver = webdriver.Chrome()
login()
time.sleep(3)

url_list = collect_job_links()
if len(url_list) == 0:
    print("No jobs found.\nMake sure you're logged in properly or tweak the position or location name.")

for url in url_list:
    apply_to_job(url)
    time.sleep(5)

driver.close()
