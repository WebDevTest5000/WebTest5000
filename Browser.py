from time import sleep

import pytest
import playwright
from playwright.sync_api import Playwright, expect
from playwright.sync_api import sync_playwright
#def function5(c):
   #x = 5
    #return c + 4

#def test_simple():
    #assert function5(5) == 9




def launch_mode(playwright: Playwright):
    browser = playwright.chromium
    launch_browser = browser.launch(headless=False)
    open_page = launch_browser.new_page()
    open_page.goto("http://google.com")
    button_page = open_page.get_by_role("link",name="Gmail")
    #assert button_page.is_enabled()
    button_page.click()
    #open_page.pause()


    button_next_page = open_page.get_by_text("Create an account").nth(2)
    button_next_page.click()
    #button2 = open_page.get_by_role("banner").get_by_text("Create an account")
    #button2.click()
    #check = expect(button2)
    if button_next_page.is_visible():
        expect(button_next_page).to_be_visible()
        print("is button visible? :",button_next_page.is_visible(), "and is button enabled?", button_next_page.is_enabled())

    print("how many :", button_next_page.count())
    #assert button_next_page.is_enabled()
    #if button_next_page.is_enabled():
    while True:
        sleep(1)
        #button_next_page.click()


with sync_playwright() as Playwright:
    launch_mode(Playwright)