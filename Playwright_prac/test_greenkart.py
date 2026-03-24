from playwright.sync_api import sync_playwright


def test_table():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
        for index in range(page.locator("th").count()):
            if page.locator("th").nth(index).filter(has_text="Price").count() > 0:
                price_col_value = index
                break
        rice_row = page.locator("tr").filter(has_text="Rice")
        assert rice_row.locator("td").nth(price_col_value).text_content() == '37'