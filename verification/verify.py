from playwright.sync_api import sync_playwright

def verify_changes():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        # Use absolute path for file://
        page.goto("file:///app/index.html")

        # 1. Verify language switcher attributes
        btn_it = page.locator("button.lang-btn", has_text="Italiano")
        print(f"ARIA pressed (it): {btn_it.get_attribute("aria-pressed")}")

        btn_en = page.locator("button.lang-btn", has_text="English")
        print(f"ARIA pressed (en): {btn_en.get_attribute("aria-pressed")}")

        # Click English
        btn_en.click()
        print("Clicked English")
        print(f"ARIA pressed (it) after click: {btn_it.get_attribute("aria-pressed")}")
        print(f"ARIA pressed (en) after click: {btn_en.get_attribute("aria-pressed")}")

        # Verify language change
        page.screenshot(path="verification/verification_en.png")

        # 2. Verify print styles (emulation)
        page.emulate_media(media="print")
        page.screenshot(path="verification/verification_print.png")

        browser.close()

if __name__ == "__main__":
    verify_changes()
