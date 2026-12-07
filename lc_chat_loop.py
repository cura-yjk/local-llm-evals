from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

llm = ChatOpenAI(base_url="http://127.0.0.1:8080/v1", api_key="not-needed", model="gemma-3", temperature=0)

REMEMBER = True # Round 1: False. Round 2: change to True.

history = [SystemMessage("You are a helpful, concise assistant. The user's name is Yusuke.")]

while True:
    user_text = input("You: ")
    if user_text.lower() in ("quit", "exit"):
        break
    
    if REMEMBER:
        history.append(HumanMessage(user_text))
        messages = [history[0]] + history[1:][-5:] # system + last five messages
    else:
        messages = [history[0], HumanMessage(user_text)]

    sent = len(messages)
    response = llm.invoke(messages)
    reply = response.content
    print("AI:", reply)
    print(f"    (sent {sent} messages)")

    if REMEMBER:
        history.append(response)