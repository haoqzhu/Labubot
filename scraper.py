import json
from playwright.async_api import async_playwright
import asyncio
import random

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/114.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Version/15.1 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) Gecko/20100101 Firefox/113.0"
]

async def scrape_labubu(proxy):
    results = []
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(
                headless=True,
                proxy={"server": proxy["server"]} if proxy else None
            )
            context = await browser.new_context(
                proxy=proxy if proxy else None,
                user_agent=random.choice(USER_AGENTS)
            )
            page = await context.new_page()
            await page.goto("https://www.popmart.com/us/new-arrivals", timeout=30000)

            cards = await page.query_selector_all("div.index_productCardCalendarContainer__B96oH")
            for card in cards:
                try:
                    await asyncio.sleep(random.uniform(1, 3)) # Random delay to mimic human behavior
                    title_el = await card.query_selector("div.index_title__9DEwH span")
                    title = await title_el.text_content() if title_el else ""
                    if "labubu" not in title.lower(): # Replace this condition for specific labubu sets
                        continue
                    href = await card.query_selector("a[href^='/us']")
                    url = await href.get_attribute("href")
                    results.append({"title": title, "url": f"https://www.popmart.com{url}"})
                except Exception as inner_err:
                    print(f"❗️ Card is missing: {inner_err}") # If a card throws an error, the bot skips it and continues processing others
            await browser.close()
    except Exception as e:
        print(f"Scraping error: {e}")
    
    return results

async def add_to_cart(product_url, storage_file="auth_state.json"):
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False) # Launch in visible mode for debugging
            context = await browser.new_context(storage_state=storage_file)
            page = await context.new_page()
            await page.goto(product_url, timeout=30000)
            await page.wait_for_selector("button[aria-label='Add to bag'], button:has-text('ADD TO BAG'), button[class*='add'], button[class*='buy'], div[class*='btn'][class*='add'], div[class*='btn'][class*='buy'], div[class*='btn'][class*='red']", timeout=10000)
            await page.click("button[aria-label='Add to bag'], button:has-text('ADD TO BAG'), button[class*='add'], button[class*='buy'], div[class*='btn'][class*='add'], div[class*='btn'][class*='buy'], div[class*='btn'][class*='red']")
            await asyncio.sleep(2)
            await browser.close()
            return True
    except Exception as e:
        print(f"❌ Failed to add to cart: {e}")
        return False
