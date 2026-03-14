import json
from backend.engine import EnergyEngine

def test_chat_json():
    engine = EnergyEngine()
    queries = [
        "What is the solar peak today?",
        "How much electricity will we consume?",
        "Is the battery charging?",
        "What is the grid status?",
        "What is a microgrid?",
        "Tell me about renewable energy",
        "hi",
        "something random?"
    ]
    
    results = []
    for q in queries:
        response = engine.chat_with_model(q)
        results.append({"query": q, "response": response})
    
    with open("test_chat_results.json", "w") as f:
        json.dump(results, f, indent=4)

if __name__ == "__main__":
    test_chat_json()
