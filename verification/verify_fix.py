from playwright.sync_api import sync_playwright

def verify_noopener(page):
    # Load the local HTML file
    import os
    file_path = f"file://{os.getcwd()}/index.html"
    page.goto(file_path)

    # Check for links with target="_blank"
    links = page.locator("a[target=_blank]")
    count = links.count()
    print(f"Found {count} links with target=_blank")

    all_good = True
    for i in range(count):
        link = links.nth(i)
        rel = link.get_attribute("rel")
        href = link.get_attribute("href")
        print(f"Link {i}: href={href}, rel={rel}")

        if "noopener" not in rel or "noreferrer" not in rel:
            print(f"ERROR: Link {href} is missing rel=\"noopener noreferrer\"")
            all_good = False

    if all_good:
        print("SUCCESS: All target=_blank links have rel=\"noopener noreferrer\"")
    else:
        print("FAILURE: Some links are missing rel=\"noopener noreferrer\"")
        exit(1)

    page.screenshot(path="verification/verification.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        verify_noopener(page)
        browser.close()
