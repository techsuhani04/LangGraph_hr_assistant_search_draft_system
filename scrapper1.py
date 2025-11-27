#web scrapping with ddg's improved efficiency and model working effectively. Draft generated in terminal. 
import requests
from bs4 import BeautifulSoup
from ddgs import DDGS  # use new package name
from groq import Groq
from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)

def search_articles(query, max_results=3):
    """Search for HR-related results only."""
    print(f"🔍 Searching the web for: {query}")
    urls = []
    refined_query = f"{query} site:forbes.com OR site:hr.com OR site:shrm.org OR site:linkedin.com OR site:businessnewsdaily.com"
    
    with DDGS() as ddgs:
        for result in ddgs.text(refined_query):
            if "href" in result:
                urls.append(result["href"])
            if len(urls) >= max_results:
                break
    return urls

def scrape_text(url):
    """Scrape text safely."""
    try:
        res = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(res.text, "html.parser")
        paragraphs = [p.get_text() for p in soup.find_all("p")]
        text = " ".join(paragraphs[:15])
        return text.strip()
    except Exception as e:
        print(f"⚠️ Error scraping {url}: {e}")
        return ""

def summarize_text(text, query):
    """Summarize using Groq (latest model)."""
    prompt = f"Summarize the following text about '{query}' in concise HR terms:\n\n{text}"
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are an HR research assistant summarizing articles into structured HR insights."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content  # Correct new format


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
