from playwright.sync_api import sync_playwright, expect
   

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://rahulshettyacademy.com/loginpagePractise/")
        with page.expect_popup() as newPage_info:
            page.locator(".blinkingText").first.click()
            child_page = newPage_info.value
            text = child_page.locator(".red").text_content()
            print(text)
            # expect(child_page.get_by_text("Please email us at mentor@rahulshettyacademy.com with below template to receive response")).to_be_visible()
