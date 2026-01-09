import os
import requests

SERPER_KEY = os.getenv("SERPER_API_KEY")

if not SERPER_KEY:
    raise RuntimeError("SERPER_API_KEY no definida")

URL = "https://google.serper.dev/search"

def serper_search(query, max_results=20):
    headers = {
        "X-API-KEY": SERPER_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "q": query,
        "num": min(max_results, 20)
    }

    r = requests.post(
        URL,
        headers=headers,
        json=payload,
        timeout=10
    )
    r.raise_for_status()

    data = r.json()
    results = []

    for item in data.get("organic", []):
        results.append({
            "url": item.get("link"),
            "title": item.get("title"),
            "snippet": item.get("snippet", "")
        })

    return results
