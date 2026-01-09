import time
import random
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"
}

def ddg_search(query, max_results=20, retries=3):
    url = f"https://html.duckduckgo.com/html/?q={quote(query)}"

    for attempt in range(retries):
        r = requests.get(url, headers=HEADERS, timeout=10)

        if r.status_code == 403:
            time.sleep(random.uniform(3, 6))
            continue

        if r.status_code != 200:
            return []

        soup = BeautifulSoup(r.text, "html.parser")
        results = []

        for res in soup.select(".result"):
            link = res.select_one(".result__a")
            snippet = res.select_one(".result__snippet")

            if not link:
                continue

            results.append({
                "url": link["href"],
                "title": link.get_text(strip=True),
                "snippet": snippet.get_text(strip=True)
            })

            if len(results) >= max_results:
                break

        return results

    return []
