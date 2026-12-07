from langchain_openai import ChatOpenAI

llm = ChatOpenAI(base_url="http://127.0.0.1:8080/v1", api_key="not-needed", model="gemma-3", temperature=0)

expected = "391"

result = llm.invoke("What is 17 x 23? Reply with just the number.")
print(type(result))
print(repr(result.content))
answer = result.content.strip()
print("PASS" if answer == expected else f"FAIL (expected {expected})")