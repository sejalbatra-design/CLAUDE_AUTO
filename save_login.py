from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False,
        args=["--start-maximized"]
    )

    context = browser.new_context(
        viewport=None
    )

    page = context.new_page()

    print("Opening Claude...")
    page.goto("https://claude.ai", wait_until="domcontentloaded")

    print("Login manually and wait for chat page...")

    # Wait until chat input appears (max 3 minutes)
    page.wait_for_selector('[contenteditable="true"]', timeout=180000)

    context.storage_state(path="auth.json")
    print("Login saved successfully!")

    browser.close()