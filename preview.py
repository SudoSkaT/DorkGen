from filters import filter_results
from search_serper import serper_search

def preview_dork(dork, max_results=30):
    raw = serper_search(dork, max_results)
    print (f"[DEBUG] RAW COUNT: {len(raw)}")
    if not raw:
        return []
    
    filtered = filter_results(raw)
    print (f"[DEBUG] FILTERED COUNT: {len(filtered)}")
    return filtered if filtered else raw[:5]
    
