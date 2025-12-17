"""
Handles URL storage and robust web scraping with HTML cleaning.
"""
import requests
from bs4 import BeautifulSoup
from typing import List, Dict

# HTTP headers to mimic a real browser
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9"
}

# List of URLs to process (move to config or external file as needed)
URLS = [
    # Add your URLs here
]

def clean_html(html: str) -> str:
    """Convert raw HTML into clean, readable text."""
    soup = BeautifulSoup(html, "lxml")
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()
    paras = [p.get_text(strip=True) for p in soup.find_all("p")]
    if len(paras) >= 5:
        return "\n".join(paras)
    text = soup.get_text(separator="\n", strip=True)
    lines = [line for line in text.split("\n") if len(line) > 40]
    return "\n".join(lines)

def fetch_and_clean(urls: List[str]) -> List[Dict]:
    """Fetch and clean text from a list of URLs."""
    documents = []
    failed_urls = []
    for url in urls:
        try:
            response = requests.get(url, headers=HEADERS, timeout=20)
            if response.status_code == 200:
                cleaned = clean_html(response.text)
                if cleaned and len(cleaned) > 500:
                    documents.append({"url": url, "text": cleaned})
                    continue
            # Fallback: reader mode
            reader_url = "https://r.jina.ai/http://" + url.replace("https://", "").replace("http://", "")
            reader_response = requests.get(reader_url, timeout=20)
            if reader_response.status_code == 200:
                cleaned = clean_html(reader_response.text)
                if cleaned and len(cleaned) > 500:
                    documents.append({"url": url, "text": cleaned})
                    continue
            failed_urls.append((url, "BLOCKED_OR_INSUFFICIENT_CONTENT"))
        except Exception as e:
            failed_urls.append((url, str(e)))
    return documents, failed_urls
