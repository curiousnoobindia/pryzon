import argparse
from urllib.parse import urljoin
import asyncio
from playwright.async_api import async_playwright , expect
import pandas as pd

parser = argparse.ArgumentParser()

parser.add_argument("--search", type=str, required=True)
parser.add_argument("--filter", type=str, default=None)

args = parser.parse_args()

async def main(search : str, filter : str | None):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False) # open chromium in headed mode
        page = await browser.new_page()
        url = "https://amazon.in" 
        await page.goto(url) #goes to amazon.in
        await page.wait_for_timeout(5000)
        print(await page.title()) # prints the page title
        await page.locator("#twotabsearchtextbox").press_sequentially(search) # types the query to search
        await page.locator("#nav-search-submit-button").click() # clicks the search button
        await page.wait_for_timeout(5000)
        if filter is not None:
            await page.locator(f"[aria-label='Apply the filter {filter} to narrow results']").click() # goes to the Brand column and selects the Brand
        await page.wait_for_timeout(5000)
        await page.locator("[for='s-result-sort-select']").select_option("price-asc-rank") # goes to the sort by section and clicks on low to high
        await page.wait_for_timeout(5000)
        products = page.locator("[data-component-type='s-search-result']")
        results = []
        await expect(products.first).to_be_visible()
        for product in await products.all():
            title_locator = product.locator("[data-cy='title-recipe'] a h2 span")
            price_locator = product.locator("[data-cy='price-recipe'] .a-price:not(.a-text-price) > .a-offscreen")
            image_locator = product.locator(".s-image-padding a:has(img)")
            
            

            if await title_locator.count() == 0:
                continue

            title = (await title_locator.first.inner_text()).strip()
            if await price_locator.count() > 0:
                price = (await price_locator.first.inner_text()).strip()
            else:
                price = "N/A"

            if await image_locator.count() > 0:
                link = await image_locator.first.get_attribute("href")
                full_link = urljoin(url, link)
            elif link == None:
                link = "N/A"

            results.append({
                "Sr no.": len(results) + 1,
                "Product Name": title,
                "Price": price,
                "Product Link": full_link,
            })
        await browser.close()
        print(f"{len(results)}. {title} - {price}")
        df = pd.DataFrame(results)
        df.to_excel("output.xlsx",index=False)
        print(f"Searched: {search} \n Brand: {filter}")

asyncio.run(main(args.search,args.filter))
