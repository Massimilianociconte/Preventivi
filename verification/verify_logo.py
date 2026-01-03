from playwright.sync_api import sync_playwright

def verify_logo_optimization():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load the local index.html file
        page.goto("file:///app/index.html")

        # Verify the logo exists and has correct attributes
        # Since there are multiple logos (one for each language), we select the first one (Italian)
        # which is visible by default
        logo = page.locator(".logo-img").first

        # Check if attributes are present
        width = logo.get_attribute("width")
        height = logo.get_attribute("height")

        print(f"Logo width attribute: {width}")
        print(f"Logo height attribute: {height}")

        if width == "430" and height == "120":
            print("SUCCESS: Logo attributes are correct.")
        else:
            print("FAILURE: Logo attributes are incorrect.")

        # Take a screenshot to verify visual appearance
        page.screenshot(path="verification/logo_verification.png")

        browser.close()

if __name__ == "__main__":
    verify_logo_optimization()
