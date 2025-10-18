import requests

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

api_key = "AIzaSyC1m0tE51CnUrQ9Pl4x7ttfQRJ_6cV0ymk"


headers = {
    "Content-Type": "application/json",
    "X-goog-api-key": api_key
}

print("🤖 Gemini Chatbot is ready! Type 'exit' to stop.\n")

while True:
    
    user_input = input("You: ").strip()

    
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("AI: Goodbye! 👋")
        break

    
    data = {
        "contents": [
            {
                "parts": [
                    {"text": user_input}
                ]
            }
        ]
    }

    try:
       
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()

        
        result = response.json()

        
        ai_text = result["candidates"][0]["content"]["parts"][0]["text"]

        print(f"AI: {ai_text}\n")

    except Exception as e:
        print("⚠️ Error:", e)
        if hasattr(e, "response") and e.response is not None:
            print("Response:", e.response.text)
