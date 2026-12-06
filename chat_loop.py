from openai import OpenAI


client = OpenAI(base_url="http://127.0.0.1:8080/v1", api_key="not-needed")

REMEMBER = True # Round 1: False. Round 2: change to True.

history = [{"role": "system", "content": "You are a helpful, concise assistant. The user's name is Yusuke."}]

while True:
    user_text = input("You: ")
    if user_text.lower() in ("quit", "exit"):
        break
    
    if REMEMBER:
        history.append({"role": "user", "content": user_text})
        messages = [history[0]] + history[1:][-5:] # system + last five messages
    else:
        messages = [history[0], {"role": "user", "content": user_text}]

    sent = len(messages)
    response = client.chat.completions.create(model="gemma-3", messages=messages)
    reply = response.choices[0].message.content
    print("AI:", reply)
    print(f"    (sent {sent} messages)")

    if REMEMBER:
        history.append({"role": "assistant", "content": reply})