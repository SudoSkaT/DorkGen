BLACKLIST = [
    "wikipedia.org",
    "stackoverflow.com",
    "github.com",
    "medium.com",
    "blog"
]

INTERESTING = [
    "backup", "uploads", "private",
    ".sql", ".zip", ".env", ".log",
    "admin", "config"
]

def score_result(result):
    score = 0
    url = result["url"].lower()
    title = result["title"].lower()
    snippet = result["snippet"].lower()

    if any(b in url for b in BLACKLIST):
        return 0

    if "index of" in title:
        score += 2

    if any(p in url for p in INTERESTING):
        score += 3

    if any(p in snippet for p in INTERESTING):
        score += 2

    return score


def filter_results(results, min_score=4):
    enriched = []
    for r in results:
        s = score_result(r)
        if s >= min_score:
            r["score"] = s
            enriched.append(r)

    return sorted(enriched, key=lambda x: x["score"], reverse=True)
