
import os
from playwright.sync_api import sync_playwright, expect

def verify_security_headers(page):
    # Load the local HTML file
    file_path = os.path.abspath("index.html")
    page.goto(f"file://{file_path}")

    # Check for CSP meta tag
    csp_meta = page.locator('meta[http-equiv="Content-Security-Policy"]')
    expect(csp_meta).to_have_count(1)

    # Verify content of CSP
    content = csp_meta.get_attribute("content")
    print(f"CSP Content: {content}")
    assert "default-src 'self'" in content
    assert "https://fonts.googleapis.com" in content

    # Check for rel="noopener noreferrer" on target="_blank" links
    # Specifically the one in footer
    footer_links = page.locator('footer a[target="_blank"]')
    count = footer_links.count()
    print(f"Found {count} footer links with target='_blank'")

    for i in range(count):
        link = footer_links.nth(i)
        rel = link.get_attribute("rel")
        print(f"Link {i} rel: {rel}")
        assert "noopener" in rel
        assert "noreferrer" in rel

    # Check functionality - Language switch
    # Initial lang should be 'it'
    assert page.get_attribute("html", "lang") == "it"

    # Switch to English
    page.click("button:text('English')")
    expect(page.locator("html")).to_have_attribute("lang", "en")

    # Take screenshot
    page.screenshot(path="verification/security_check.png")
    print("Verification complete, screenshot saved.")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        try:
            verify_security_headers(page)
        except Exception as e:
            print(f"Verification failed: {e}")
            exit(1)
        finally:
            browser.close()
