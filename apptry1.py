# simple-ai-chatbot
# Project: My First AI Integration Step
# Author: Arslan

def get_ai_insight(topic):
    # Ye dictionary AI ke knowledge base ki tarah kaam kar rahi hai
    insights = {
        "coding": "AI can help you write code 10x faster using tools like Copilot.",
        "future": "The future of Software Engineering is AI-powered applications.",
        "learning": "Focus on Python and APIs to stay ahead in the 5th semester."
    }
    
    # Topic check karna aur response dena
    return insights.get(topic.lower(), "That's a great topic! AI is changing every field.")

print("--- Welcome to Arslan's AI Insight Tool ---")
choice = input("Enter a topic (coding/future/learning): ")

result = get_ai_insight(choice)
print(f"\nAI Insight: {result}")