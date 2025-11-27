#USNG GROQ API
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from config import GROQ_API_KEY

# ✅ Initialize Groq model
# Use the correct model name:
llm = ChatGroq(model="mixtral-8x7b-32768", api_key=GROQ_API_KEY)

# ✅ Web search tool
search_tool = DuckDuckGoSearchRun()

# --- Graph node functions ---
def search_node(state):
    query = state["query"]
    print(f"🔍 Searching the web for: {query}")
    result = search_tool.run(query)
    return {"search_results": result}

def draft_node(state):
    print("📝 Creating HR summary draft...")
    prompt = f"Summarize the following HR-related search results in 5 bullet points:\n\n{state['search_results']}"
    response = llm.invoke([{"role": "user", "content": prompt}])
    return {"draft": response.content}

def review_node(state):
    print("✅ Reviewing and refining the draft...")
    prompt = f"Refine the following HR summary for clarity and professionalism:\n\n{state['draft']}"
    response = llm.invoke([{"role": "user", "content": prompt}])
    return {"final_summary": response.content}

# --- Build the LangGraph ---
graph = StateGraph(dict)

graph.add_node("search", search_node)
graph.add_node("draft", draft_node)
graph.add_node("review", review_node)

graph.add_edge(START, "search")
graph.add_edge("search", "draft")
graph.add_edge("draft", "review")
graph.add_edge("review", END)

# ✅ Compile graph
app_graph = graph.compile()



#Using OPENAI
""" 
from langgraph.graph import StateGraph
from typing import TypedDict
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from config import OPENAI_API_KEY

# --- Define the State structure ---
# Each step (node) reads and updates parts of this state
class HRState(TypedDict, total=False):
    query: str
    search_results: str
    draft: str

# --- Initialize LLM and Search Tool ---
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3,
    api_key=OPENAI_API_KEY
)
search_tool = DuckDuckGoSearchRun()

# --- Node 1: Web Search ---
def web_search_node(state: HRState):
    query = state["query"]
    print(f"🔍 Searching the web for: {query}")
    results = search_tool.run(query)
    return {"search_results": results}

# --- Node 2: Draft Generation ---
def draft_node(state: HRState):
    info = state["search_results"]
    print("📝 Creating HR summary draft...")
    prompt = f"Write a short, professional HR summary or draft based on this info:\n{info}"
    response = llm.invoke([{"role": "user", "content": prompt}])
    return {"draft": response.content}

# --- Build the LangGraph workflow ---
graph = StateGraph(HRState)
graph.add_node("search", web_search_node)
graph.add_node("draft", draft_node)

# Entry point (first node)
graph.set_entry_point("search")

# Connect nodes (search → draft)
graph.add_edge("search", "draft")

# Compile the graph for execution
app_graph = graph.compile()

"""