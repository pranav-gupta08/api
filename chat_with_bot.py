import openai


openai.api_key = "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"

def ask_chatgpt(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",   # You can also use "gpt-4" if you have access
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,  # Controls creativity of responses
            max_tokens=10    # Maximum length of response
        )
        return response.choices[0].message['content'].strip()
    except Exception as e:
        return f"[ERROR] {str(e)}"
    
if __name__ == "__main__":
    print("Type 'quit' to exit the chatbot.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        answer = ask_chatgpt(user_input)
        print("Chatbot:", answer)
