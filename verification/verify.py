from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Load the local index.html file
        cwd = os.getcwd()
        page.goto(f"file://{cwd}/index.html")

        # Verify title
        print(f"Title: {page.title()}")

        # Verify script loaded and language switching works
        # Click "English" button
        page.click('.lang-btn[data-lang-code="en"]')

        # Check if english content is visible
        en_div = page.locator('div[data-lang="en"]')
        if 'active' in en_div.get_attribute('class'):
            print("English content active")
        else:
            print("English content NOT active")

        # Check if script.js is loaded (by virtue of logic working)

        # Check for CSP meta tag
        csp = page.locator('meta[http-equiv="Content-Security-Policy"]')
        if csp.count() > 0:
            print("CSP meta tag found")
            print(f"CSP content: {csp.get_attribute('content')}")
        else:
            print("CSP meta tag NOT found")

        # Check for rel="noopener noreferrer"
        link = page.locator('footer a[href="https://www.webnovis.com"]').first
        rel = link.get_attribute('rel')
        print(f"Link rel attribute: {rel}")

        page.screenshot(path="verification/screenshot.png")
        browser.close()

if __name__ == "__main__":
    run()
