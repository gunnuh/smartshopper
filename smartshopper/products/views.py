from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.core.cache import cache
from .fetcher import fetch_products

async def search_products(request):
    query = request.GET.get("q", "")
    if not query:
        return JsonResponse({"error": "Missing query parameter ?q="}, status=400)

    # check cache
    cached_data = cache.get(query)
    if cached_data:
        results = cached_data
    else:
        results = await fetch_products(query)
        cache.set(query, results, timeout=600)

    # --- Pagination ---
    page = int(request.GET.get("page", 1))
    page_size = int(request.GET.get("page_size", 5))
    start = (page - 1) * page_size
    end = start + page_size
    paginated = results[start:end]

    # --- Filtering (by brand) ---
    brand_filter = request.GET.get("brand")
    if brand_filter:
        paginated = [r for r in paginated if r.get("brand") == brand_filter]

    return JsonResponse({
        "query": query,
        "page": page,
        "page_size": page_size,
        "total_results": len(results),
        "results": paginated
    })