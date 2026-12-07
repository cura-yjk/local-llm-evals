import json
from openai import OpenAI, APIConnectionError

client = OpenAI(base_url="http://127.0.0.1:8080/v1", api_key="not-needed")

class ChatSession:
    def __init__(self, system_prompt, window=5):
        self.history = [{"role": "system", "content": system_prompt}]
        self.window = window

    def add(self, role, text):
        self.history.append({"role": role, "content": text})

    def messages(self):
        return [self.history[0]] + self.history[1:][-self.window:]

    def last_reply(self):
        for m in reversed(self.history):
            if m["role"] == "assistant":
                return m["content"]
        return None

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    def load(self, path):
        try:
            with open(path, encoding="utf-8") as f:
                self.history = json.load(f)
            return True
        except FileNotFoundError:
            print(f"No file at {path}, starting fresh")
            return False
    
    def ask(self, text):
        self.add("user", text)
        try:
            response = client.chat.completions.create(model="gemma-3", messages=self.messages())
        except APIConnectionError:
            self.history.pop()   # remove the user message again
            return "[server is down]"
        reply = response.choices[0].message.content
        self.add("assistant", reply)
        return reply

s = ChatSession("You are a helpful, concise assistant. The user's name is Yusuke.")
s.load("history.json")

while True:
    user_text = input("You: ")
    if user_text.lower() in ("quit", "exit"):
        s.save("history.json")
        break
    print("AI:", s.ask(user_text))