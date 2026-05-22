from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        user_data_dir="./whatsapp_session",
        headless=False,
        channel="chrome",
        args=["--disable-blink-features=AutomationControlled"]
    )

    page = browser.new_page()
    page.goto("https://web.whatsapp.com")
    time.sleep(10)

    print("Manually click Papa chat, then click the + icon...")
    time.sleep(8)  # you have 8 sec

    # Find all inputs after menu opens
    inputs = page.locator('input[type="file"]').all()
    print(f"Found {len(inputs)} file inputs")
    for inp in inputs:
        print("accept:", inp.get_attribute("accept"))

    input("Press Enter to close...")
    browser.close()