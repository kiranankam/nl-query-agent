from graph import build_graph

def run(question: str):
    agent = build_graph()
    result = agent.invoke({"question": question})
    
    print("\n--- RESULT ---")
    print(f"Question   : {result['question']}")
    print(f"Query JSON : {result['query_json']}")
    print(f"Analysis   : {result['analysis']}")

if __name__ == "__main__":
    run("What were the total sales last quarter?")