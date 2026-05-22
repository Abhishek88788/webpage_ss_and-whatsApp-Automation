from playwright.sync_api import sync_playwright
import time
import os

# ── Hardcoded config ──────────────────────────────────────
TARGET_URL = "https://github.com"
SCREENSHOT_PATH = os.path.abspath("screenshot.png")
CONTACTS = ["Papa", "ansh"]
# ─────────────────────────────────────────────────────────

def take_screenshot(page):
    print(f"Opening {TARGET_URL}...")
    page.goto(TARGET_URL)
    page.wait_for_load_state("networkidle")
    time.sleep(3)
    page.screenshot(path=SCREENSHOT_PATH)
    print(f"✅ Screenshot saved!")

def send_to_contact(page, contact):
    print(f"\nSending to {contact}...")
    page.goto("https://web.whatsapp.com")
    time.sleep(10)

    # Search contact
    page.keyboard.press("Control+Alt+/")
    time.sleep(1)
    page.keyboard.type(contact)
    time.sleep(3)

    # Click contact
    page.locator(f'span[title="{contact}"]').first.click()
    time.sleep(2)

    # Click + attach icon
    page.locator('span[data-icon="plus-rounded"]').click()
    time.sleep(2)

    # Click Photos & Videos via hidden input
    with page.expect_file_chooser() as fc_info:
        page.locator('input[accept="image/*,video/mp4,video/3gpp,video/quicktime"]').evaluate("el => el.click()")

    file_chooser = fc_info.value
    file_chooser.set_files(SCREENSHOT_PATH)
    print(f"📎 File attached!")
    time.sleep(3)

    # Send
    page.keyboard.press("Enter")
    time.sleep(2)
    print(f"✅ Sent to {contact}!")

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        user_data_dir="./whatsapp_session",
        headless=False,
        channel="chrome",
        args=["--disable-blink-features=AutomationControlled"]
    )

    # Page 1 - screenshot
    page1 = browser.new_page()
    take_screenshot(page1)
    page1.close()

    # Page 2 - whatsapp
    page2 = browser.new_page()
    for contact in CONTACTS:
        send_to_contact(page2, contact)

    print("\n✅ All done!")
    browser.close()