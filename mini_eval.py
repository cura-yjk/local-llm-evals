import re
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:8080/v1", api_key="not-needed")

RUNS = 5

tests = [
    {"question": "What is 17 x 23?", "expected": "391"},
    {"question": "What is the capital of Australia?", "expected": "canberra"},
    {"question": "What is the symbol of gold?", "expected": "au"},
    {"question": "Which is larger, 9.9 or 9.11?", "expected": "9.9"},
    {"question": "How many letter r's are in the word strawberry?", "expected": "3"},
    {"question": "A shirt costs $2,400 and is 15% off, what's the final price?", "expected": "2040"},
    {"question": "What day of the week was January 1, 2000", "expected": "saturday"},
    {"question": "How many months have 28 days?", "expected": "12"},
    {"question": "Sally has 3 brothers. Each brother has 2 sisters. How many sisters does Sally have?", "expected": "1"},
    {"question": "How many letter e's are in the word experience?", "expected": "4"},
    # Same shirt question, but the model may think first:
    {"question": "A shirt costs $2,400 and is 15% off, what's the final price?", "expected": "2040", "step_by_step": True},
    {"question": "How many letter e's are in the word experience?", "expected": "4", "step_by_step": True},
]


def last_number(text):
    numbers = re.findall(r"\d+(?:\.\d+)?", text.replace(",", ""))
    return numbers[-1] if numbers else None

def ask(question, step_by_step=False):
    if step_by_step:
        prompt = question + " Work it out step by step, then write only the final number on the last line."
    else:
        prompt = question + " Reply with only the answer, no explanation."
    response = client.chat.completions.create(
        model="gemma-3",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    return response.choices[0].message.content

WORDS = {"zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
         "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10",
         "eleven": "11", "twelve": "12"}

def clean(text):
    text = text.lower().replace("$", "").replace("¥", "").replace(",", "").replace("*", "")
    text = text.strip().rstrip(".")
    return WORDS.get(text, text)

def grade(test):
    step = test.get("step_by_step", False)
    raw = ask(test["question"], step)
    if step:
        lines = [line for line in raw.strip().splitlines() if line.strip()]
        return last_number(lines[-1]) == test["expected"]
    return clean(raw) == test["expected"]

for test in tests:
    wins = sum(grade(test) for _ in range(RUNS))
    label = " [step-by-step]" if test.get("step_by_step") else ""
    print(f"{wins}/{RUNS} | {test['question']}{label}")