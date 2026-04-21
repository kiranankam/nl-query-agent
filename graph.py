import json
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
from prompts import PARSE_QUERY_PROMPT, ANALYZE_RESULT_PROMPT
from mock_data import execute_mock_query

load_dotenv()

# --- State ---
class AgentState(TypedDict):
    question: str
    query_json: dict
    query_result: dict
    analysis: str

# --- LLM ---
llm = ChatGroq(model="llama-3.1-8b-instant")

# --- Nodes ---
def parse_input(state: AgentState) -> AgentState:
    print(">> Parsing natural language to query JSON...")
    prompt = PARSE_QUERY_PROMPT.format(question=state["question"])
    response = llm.invoke([HumanMessage(content=prompt)])
    print(f"   Response: {repr(response)}")
    
    try:
        query_json = json.loads(response.content)
    except json.JSONDecodeError:
        query_json = {"metric": "unknown", "filters": {}, "time_range": "all", "aggregation": "sum"}
    
    print(f"   Query JSON: {query_json}")
    return {**state, "query_json": query_json}

def execute_query(state: AgentState) -> AgentState:
    print(">> Executing query...")
    result = execute_mock_query(state["query_json"])
    print(f"   Result: {result}")
    return {**state, "query_result": result}

def analyze_result(state: AgentState) -> AgentState:
    print(">> Analyzing result...")
    prompt = ANALYZE_RESULT_PROMPT.format(result=state["query_result"])
    response = llm.invoke([HumanMessage(content=prompt)])
    return {**state, "analysis": response.content}

# --- Build Graph ---
def build_graph():
    graph = StateGraph(AgentState)
    
    graph.add_node("parse_input", parse_input)
    graph.add_node("execute_query", execute_query)
    graph.add_node("analyze_result", analyze_result)
    
    graph.set_entry_point("parse_input")
    graph.add_edge("parse_input", "execute_query")
    graph.add_edge("execute_query", "analyze_result")
    graph.add_edge("analyze_result", END)
    
    return graph.compile()