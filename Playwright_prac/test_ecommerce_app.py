from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils

def test_e2e_web_api(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #create_order
    api_utils = APIUtils()
    response = api_utils.create_order(playwright)

    #login
    page.goto("https://rahulshettyacademy.com/client")
    page.locator("#userEmail").fill("fazil@gmail.com")
    page.locator("#userPassword").fill("Fazil@123")
    page.locator("#login").click()

    #order history
    page.get_by_role("button", name="ORDERS").click()
    order_id = response["orders"][0]
    expect(page.get_by_text(order_id)).to_be_visible()