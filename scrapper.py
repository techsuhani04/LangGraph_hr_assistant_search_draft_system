import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
from groq import Groq
from config import GROQ_API_KEY

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

def search_articles(query, max_results=3):
    """Searches DuckDuckGo for the query and returns top result URLs."""
    print(f"🔍 Searching the web for: {query}")
    urls = []
    with DDGS() as ddgs:
        for result in ddgs.text(query):
            urls.append(result["href"])
            if len(urls) >= max_results:
                break
    return urls

def scrape_text(url):
    """Scrape visible paragraph text from a web page."""
    try:
        res = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(res.text, "html.parser")
        paragraphs = soup.find_all("p")
        return " ".join(p.get_text() for p in paragraphs[:10])  # first few paragraphs
    except Exception as e:
        print(f"⚠️ Error scraping {url}: {e}")
        return ""

def summarize_text(text, query):
    """Summarize scraped text using Groq LLM."""
    prompt = f"""
    You are an HR assistant. Summarize the following information about '{query}'
    in simple and professional HR terms. Highlight 3-4 main insights or trends.
    Text:
    {text}
    """
    response = client.chat.completions.create(
        model="llama3-8b-8192",  # confirmed working
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]

def run_hr_scraper(query):
    urls = search_articles(query)
    summaries = []

    for url in urls:
        print(f"🌐 Fetching: {url}")
        text = scrape_text(url)
        if text:
            summary = summarize_text(text, query)
            summaries.append((url, summary))

    print("\n✅ HR Research Summary:\n")
    for i, (url, summary) in enumerate(summaries, 1):
        print(f"📄 Source {i}: {url}\n")
        print(summary)
        print("\n" + "-"*80 + "\n")

if __name__ == "__main__":
    query = input("Enter your HR-related query: ")
    run_hr_scraper(query)

