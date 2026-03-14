from backend.engine import EnergyEngine

def test_chat():
    engine = EnergyEngine()
    queries = [
        "What is the solar peak today?",
        "How much electricity will we consume?",
        "Is the battery charging?",
        "What is the grid status?",
        "What is a microgrid?",
        "Tell me about renewable energy",
        "How is the system performing?",
        "Random gibberish question?"
    ]
    
    print("Testing AI Chat Intelligence:\n")
    for q in queries:
        print(f"User: {q}")
        response = engine.chat_with_model(q)
        print(f"AI: {response}\n")

if __name__ == "__main__":
    test_chat()
