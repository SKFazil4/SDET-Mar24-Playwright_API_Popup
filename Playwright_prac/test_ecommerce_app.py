from playwright.sync_api import sync_playwright, Playwright

from utils.apiBase import APIUtils

def test_e2e_web_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #create_order
    api_utils = APIUtils()
    api_utils.create_order(playwright)

    #login
    page.goto("https://rahulshettyacademy.com/client")
    page.locator("#userEmail").fill("fazil@gmail.com")
    page.locator("#userPassword").fill("Fazil@123")
    page.locator("#login").click()

    #order history