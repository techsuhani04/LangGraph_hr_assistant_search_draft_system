
# 📘 LangGraph_hr_assistant_search_draft_system

A complete **HR Research Assistant System** that performs:

- Web scraping from HR-specific & business websites  
- Text extraction  
- Summarization using Groq LLM  
- Markdown draft generation  
- Optional graph-based workflow execution  
- Support for multiple scraper modes  

This project uses Python, DuckDuckGo Search (DDGS), BeautifulSoup, LangGraph‑style pipeline logic, and Groq LLM models.

---

## 📁 Project Structure

LangGraph_hr_assistant_search_draft_system/
```
├── scrapper.py
├── scrapper1.py
├── scrapper_md.py
│
├── config.py
├── graph_engine.py
├── run_assistant.py
│
├── data/
│   └── info.txt
│
├── drafts/
│   └── *.md
│
├── .env
├── requirements.txt
└── README.md
```

---

## 🚀 Features

### ✔ Web Scraping  
From HR‑focused websites like Forbes, SHRM, HRZone, Gartner, Business Insider, LinkedIn Pulse.

### ✔ Multiple Scraper Modes  
| Script | Purpose |
|-------|---------|
| **scrapper.py** | Basic scraper + simple LLM summary |
| **scrapper1.py** | Cleaner, faster HR‑specific summaries |
| **scrapper_md.py** | Full markdown draft generator (saved in `/drafts`) |

### ✔ AI Summaries (Groq LLM)
Supports:
- `llama3-8b-8192`
- `llama-3.1-8b-instant`

### ✔ Workflow Engine (graph_engine.py)
LangGraph-style workflow for:
- search → scrape → summarize → draft

### ✔ Command Runner (run_assistant.py)
CLI tool to run the full pipeline.

---

## 🛠️ Installation

### 1️⃣ Clone repo
```
git clone <your-repo-url>
cd LangGraph_hr_assistant_search_draft_system
```

### 2️⃣ Install dependencies
```
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_groq_key_here
```
---

## 📌 File Breakdown

### **1. scrapper.py**
Basic DuckDuckGo search → scrape → summarize.

### **2. scrapper1.py**
Improved targeted HR search, cleaner summaries.

### **3. scrapper_md.py**
Full markdown report generator + saves `.md` drafts.

### **4. config.py**
Loads `.env`, initializes Groq LLM client.

### **5. graph_engine.py**
Workflow orchestration (LangGraph style).

### **6. run_assistant.py**
CLI runner for full assistant pipeline.

---

## ▶️ Running the Tools

### Basic scraper:
```
python scrapper.py
```

### Improved HR scraper:
```
python scrapper1.py
```

### Markdown draft generator:
```
python scrapper_md.py
```

### LangGraph-style workflow:
```
python run_assistant.py
```

---

## 📡 Output

Markdown drafts saved to:
```
/drafts/query_name.md
```

---

## 📦 Requirements
```
requests
beautifulsoup4
ddgs
groq
python-dotenv
```

---

## 🧠 Future Enhancements
- Add FastAPI API layer  
- Add vector search + embeddings  
- Convert markdown to PDF  
- Add web dashboard  

---

## 🎉 End of README  
