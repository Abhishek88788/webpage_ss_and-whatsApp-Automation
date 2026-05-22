from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        user_data_dir="./whatsapp_session",  # saves your login
        headless=False
    )
    page = browser.new_page()
    page.goto("https://web.whatsapp.com")
    
    print("Scan QR code now... waiting 30 seconds")
    time.sleep(30)  # you have 30 sec to scan
    
    print("Session saved! You won't need to scan again.")
    browser.close()