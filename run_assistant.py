from graph_engine import app_graph

def run_hr_search(query):
    print(f"🧠 Running HR Assistant for query: {query}")
    result = app_graph.invoke({"query": query})
    print("\n✅ Final Draft:")
    print(result["draft"])

if __name__ == "__main__":
    q = input("Enter your HR-related query: ")
    run_hr_search(q)
