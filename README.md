# 🛒 SmartShopper - Real-time Product Info API

SmartShopper is a Django-based API that fetches **real-time product information** (name, brand, price, weight, thumbnail, and link) from **Google Shopping** using [SerpAPI](https://serpapi.com/).  
It is optimized for speed using **async requests, parallel fetching, and caching**.

---

## Features
- Search products by name

- Fetch results from Google Shopping in real-time
- Extract brand, price, and estimated weight
- Async requests for speed
- Simple Django API endpoint (`/api/v1/search/`)

---

## Tech Stack
- Python 3.11+
- Django 5
- HTTPX (async requests)
- SerpAPI
- SQLite (default Django DB)

---
## set up instructions
1. **Clone the repository**
   ```bash
   git clone https://github.com/gunnuh/smartshopper.git
   cd smartshopper

2. **Create and activate a virtual environment**
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On Linux/Mac

3. **Install dependencies**
pip install -r requirements.txt

4. **Set your SerpAPI key**
In products/fetcher.py, replace:

SERP_API_KEY = "YOUR_SERP_API_KEY"

5. **Run migrations & start server**
python manage.py migrate
python manage.py runserver
