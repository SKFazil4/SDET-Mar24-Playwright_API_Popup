from playwright.sync_api import sync_playwright

def test_alert():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://rahulshettyacademy.com/AutomationPractice/")

        page.on("dialog", lambda dialog: dialog.accept())
        page.wait_for_timeout(2000)
        page.locator("#alertbtn").click()
        page.wait_for_timeout(2000)