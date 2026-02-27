from playwright.sync_api import sync_playwright
import schedule
import time

def send_message():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="auth.json")
        page = context.new_page()

        page.goto("https://claude.ai")

        try:
            page.wait_for_selector('[contenteditable="true"]', timeout=15000)

            page.locator('[contenteditable="true"]').first.fill("Hi")
            page.keyboard.press("Enter")

            print("Message sent!")

            page.wait_for_timeout(5000)

        except:
            print("Login expired. Run save_login.py again.")

        browser.close()

schedule.every(4).hours.do(send_message)

print("Automation started...")

send_message()

while True:
    schedule.run_pending()
    time.sleep(60)
    