from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.popmart.com/us/user/login")
    print("Log in to your account manually...")
    input("Press Enter after login...")
    context.storage_state(path="auth_state.json")
    browser.close()