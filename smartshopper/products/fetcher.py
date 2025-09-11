import httpx
import asyncio
import re
from django.core.cache import cache

SERP_API_KEY = "YOUR_API_KEY"  #ENTER YOUR API KEY HERE TO USE THIS API AND THEN YOU ARE GOOD TO GO

weight_pattern = re.compile(
    r"(\d+(\.\d+)?\s?(oz|g|kg|lb|ml|l))",
    re.IGNORECASE
)

async def fetch_from_serpapi(query: str):
    url = "https://serpapi.com/search.json"
    params = {
        "engine": "google_shopping",
        "q": query,
        "api_key": SERP_API_KEY,
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        data = response.json()

    results = []
    for item in data.get("shopping_results", []):
        title = item.get("title", "")
        price = item.get("price")
        source = item.get("source")
        link = item.get("link")
        thumbnail = item.get("thumbnail")

        # Try to extract weight (e.g., "16 oz", "500g", "1kg") from the title
        # Better weight extraction

        match = weight_pattern.search(title)
        weight = match.group(0) if match else None


        results.append({
            "name": title,
            "brand": source,
            "price": price,
            "weight": weight,
            "link": link,
            "thumbnail": thumbnail,
        })

    return results

'''
# dummy inputs for testing
async def fetch_from_source_a(query: str):
    await asyncio.sleep(1)
    return [{"name": f"{query} - WholeFoods", "brand": "WholeFoods", "price": "$4.99"}]

async def fetch_from_source_b(query: str):
    await asyncio.sleep(1.5)
    return [{"name": f"{query} - Jif", "brand": "Jif", "price": "$3.79"}]
'''

async def fetch_products(query: str):
    # Check cache first
    cached = cache.get(query)
    if cached:
        return cached

    # Otherwise fetch fresh data
    results = await fetch_from_serpapi(query)

    # Save to cache for 10 minutes
    cache.set(query, results, timeout=600)

    return results
