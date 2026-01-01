import os
from playwright.sync_api import sync_playwright

def verify_print():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Get absolute path to index.html
        cwd = os.getcwd()
        url = f"file://{cwd}/index.html"

        print(f"Navigating to: {url}")
        page.goto(url)

        # Emulate print media
        page.emulate_media(media="print")

        # Take screenshot
        output_path = f"{cwd}/verification/print_before.png"
        page.screenshot(path=output_path, full_page=True)
        print(f"Screenshot saved to: {output_path}")

        browser.close()

if __name__ == "__main__":
    verify_print()
