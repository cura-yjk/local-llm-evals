from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

history = [SystemMessage("You are concise. The user's name is Yusuke."),
           HumanMessage("Hi"),
           AIMessage("Hello Yusuke!")]

for m in history:
    print(m.type, "|", m.content)
print(history[1:][-5:] == history[1:])