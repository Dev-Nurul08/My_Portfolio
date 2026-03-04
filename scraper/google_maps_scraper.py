from playwright.sync_api import sync_playwright
import time

def scrape_google_maps(query, max_results=50):

    results = []

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)   # headless = faster
        page = browser.new_page()

        page.goto(f"https://www.google.com/maps/search/{query}")

        time.sleep(5)

        # scroll results panel
        for _ in range(5):
            page.mouse.wheel(0, 5000)
            time.sleep(1)

        listings = page.locator("div[role='article']")
        count = listings.count()

        print("Listings found:", count)

        for i in range(min(count, max_results)):

            listing = listings.nth(i)

            try:
                name = listing.locator("div.fontHeadlineSmall").inner_text()
            except:
                name = "N/A"

            try:
                rating = listing.locator("span.fontBodyMedium span").first.inner_text()
            except:
                rating = "N/A"

            try:
                address = listing.locator("div.fontBodyMedium").last.inner_text()
            except:
                address = "N/A"

            results.append({
                "business_name": name,
                "rating": rating,
                "address": address,
                "industry": query
            })

        browser.close()

    return results