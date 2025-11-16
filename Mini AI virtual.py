from groq import Groq

client = Groq(api_key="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")   

messages = []

def completion(user_message):
    global messages

    messages.append({
        "role": "user",
        "content": user_message
    })

    chat_completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )
 
    reply = chat_completion.choices[0].message.content

    messages.append({
        "role": "assistant",
        "content": reply
    })

    print("Assistant:", reply)

if __name__ == "__main__":
    print("Hey! I am your Mini AI. How can I help you?")

    while True:
        user_input = input("You: ")
        completion(user_input)
