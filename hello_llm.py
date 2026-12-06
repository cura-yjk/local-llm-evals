from openai import OpenAI

# Point the client at YOUR PC instead of OpenAI's servers
client = OpenAI(base_url="http://127.0.0.1:8080/v1", api_key="not-needed")

expected = "391"  # test-first: write the answer before asking

response = client.chat.completions.create(
    model="gemma-3",  # llama-server ignores this and uses the loaded model
    messages=[{"role": "user", "content": "What is 17 × 23? Reply with just the number."}],
    temperature=0,  # 0 = same answer every run, good for testing
)

answer = response.choices[0].message.content.strip()
print("Model said:", answer)
print("PASS" if answer == expected else f"FAIL (expected {expected})")