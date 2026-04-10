from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import pytest
import time

def test_open_amazon():
    driver = webdriver.Chrome()
    driver.get("https://adnabu-store-assignment1.myshopify.com/password")
    time.sleep(5)
    login_page = driver.find_element(By.ID, "password")
    driver.execute_script("arguments[0].type='text'", login_page)
    login_page.send_keys("AdNabuQA")
    time.sleep(1)

    submit_btn = driver.find_element(By.XPATH, "//button[text()='Enter']")
    submit_btn.click()


def test_search_amazon():
     driver = webdriver.Chrome()
     driver.maximize_window()
     driver.get("https://adnabu-store-assignment1.myshopify.com/password")
     time.sleep(5)
     login_page = driver.find_element(By.ID, "password")
     driver.execute_script("arguments[0].type='text'", login_page)
     login_page.send_keys("AdNabuQA")
     time.sleep(1)

     submit_btn = driver.find_element(By.XPATH, "//button[text()='Enter']")
     submit_btn.click()

     wait = WebDriverWait(driver, 10)
     search_box = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "header__search")))
     search_box.click()

     wait = WebDriverWait(driver, 10)
     search_field = wait.until(EC.element_to_be_clickable((By.ID, "Search-In-Modal")))

     search_field.send_keys("snowboard")
     search_field.send_keys(Keys.ENTER)
     time.sleep(5)

     wait = WebDriverWait(driver, 10)
     product_click = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/main/section/div/div[2]/div/div/ul/li[2]/div/div/div[2]/div[1]/h3/a")))
     product_click.click()
     time.sleep(5)


def test_select_cart_add():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://adnabu-store-assignment1.myshopify.com/password")
    time.sleep(5)
    login_page = driver.find_element(By.ID, "password")
    driver.execute_script("arguments[0].type='text'", login_page)
    login_page.send_keys("AdNabuQA")
    time.sleep(1)

    submit_btn = driver.find_element(By.XPATH, "//button[text()='Enter']")
    submit_btn.click()

    wait = WebDriverWait(driver, 10)
    search_box = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "header__search")))
    search_box.click()

    wait = WebDriverWait(driver, 10)
    search_field = wait.until(EC.element_to_be_clickable((By.ID, "Search-In-Modal")))

    search_field.send_keys("snowboard")
    search_field.send_keys(Keys.ENTER)
    time.sleep(5)

    wait = WebDriverWait(driver, 10)
    product_click = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/main/section/div/div[2]/div/div/ul/li[2]/div/div/div[2]/div[1]/h3/a")))
    product_click.click()
    time.sleep(5)

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://adnabu-store-assignment1.myshopify.com/password")
    time.sleep(5)
    login_page = driver.find_element(By.ID, "password")
    driver.execute_script("arguments[0].type='text'", login_page)
    login_page.send_keys("AdNabuQA")
    time.sleep(1)

    submit_btn = driver.find_element(By.XPATH, "//button[text()='Enter']")
    submit_btn.click()

    wait = WebDriverWait(driver, 10)
    search_box = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "header__search")))
    search_box.click()

    wait = WebDriverWait(driver, 10)
    search_field = wait.until(EC.element_to_be_clickable((By.ID, "Search-In-Modal")))

    search_field.send_keys("snowboard")
    search_field.send_keys(Keys.ENTER)
    time.sleep(5)

    wait = WebDriverWait(driver, 10)
    product_click = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/main/section/div/div[2]/div/div/ul/li[2]/div/div/div[2]/div[1]/h3/a")))
    product_click.click()
    time.sleep(5)

    add_btn = driver.find_element(By.NAME, "add")
    add_btn.click()


















