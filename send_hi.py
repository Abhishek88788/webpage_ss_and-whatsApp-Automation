from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        user_data_dir="./whatsapp_session",
        headless=False
    )

    page = browser.new_page()
    page.goto("https://web.whatsapp.com")
    time.sleep(15)  # just wait 15 sec

    # Take screenshot to see what's on screen
    page.screenshot(path="wa_debug.png")
    print("Screenshot saved as wa_debug.png")
    print("Page title:", page.title())

    input("Press Enter to close...")
    browser.close()