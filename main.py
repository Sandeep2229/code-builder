import os
import json
from memory import save_to_chroma
from dotenv import load_dotenv
from graph import build_graph

load_dotenv()

def load_memory():
    try:
        with open("agent_memory.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_memory(reasoning_log):
    if reasoning_log:
        existing = load_memory()
        combined = existing + reasoning_log
        with open("agent_memory.json", "w") as f:
            json.dump(combined, f, indent=2)

def run_code_builder(feature_request: str):
    graph = build_graph()

    initial_state = {
        "feature_request": feature_request,
        "design_spec": None,
        "frontend_code": None,
        "backend_code": None,
        "test_cases": None,
        "bugs_found": None,
        "reasoning_log": load_memory(),
        "current_stage": "start",
        "revision_count": 0,
        "status": "in_progress",
        "routing_table": None,
        "escalation_flag": None,
        "escalation_note": None,
        "message_inbox": None,
    }

    print("\n=== Code Builder System Starting ===\n")

    result = graph.invoke(initial_state)

    print("\n=== DESIGN SPEC ===")
    print(result["design_spec"])
    
    print("\n=== FRONTEND CODE ===")
    print(result["frontend_code"])
    
    print("\n=== BACKEND CODE ===")
    print(result["backend_code"])
    
    print("\n=== TEST CASES ===")
    print(result["test_cases"])
    

    print("\n=== STATUS:", result["status"], "===")
    
    if result.get("escalation_flag"):
        print("\n=== ESCALATION ALERT ===")
        print(result["escalation_note"])
        print("========================\n")

    save_memory(result.get("reasoning_log"))
    save_to_chroma(result.get("reasoning_log"))

if __name__ == "__main__":
    run_code_builder(
        "Build a login page with email and password authentication"
    )