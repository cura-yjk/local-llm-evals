# Local LLM Mini Eval

A small evaluation harness that tests a local LLM (Gemma 3 4B, running on llama.cpp with CUDA on an RTX 3080 Ti) against questions with known answers, and measures how prompt changes affect accuracy.

## Setup

1. Run llama.cpp's server locally:
   `llama-server -hf ggml-org/gemma-3-4b-it-GGUF --port 8080`
2. Install dependencies:
   `pip install -r requirements.txt`
3. Run the eval:
   `python mini_eval.py`

Each question is asked 5 times (`temperature=0`) and scored as a pass rate.

## Results

| Question | Direct answer | Step-by-step |
|---|---|---|
| 17 × 23 | 5/5 | – |
| Capital of Australia | 5/5 | – |
| Symbol of gold | 5/5 | – |
| 9.9 vs 9.11 | 5/5 | – |
| r's in "strawberry" | 5/5 | – |
| Shirt price, 15% off | **0/5** | **5/5** |
| Day of Jan 1, 2000 | 5/5 | – |
| Months with 28 days | 5/5 | – |
| Sally's sisters | 5/5 | – |
| e's in "experience" | **0/5** | **5/5** |

## Findings

- **Chain-of-thought prompting fixed multi-step math:** the shirt-price question went from 0/5 to 5/5 just by asking the model to work it out step by step.
- **The grader matters as much as the model:** answers like `"three"`, `"$2040"` and `"Final Answer: 4"` were correct but failed exact matching. I added normalization (number words → digits, stripping `$`, `¥` and commas) and last-number extraction.
- **A right answer can come from wrong reasoning:** for "experience", the model answered 4 correctly but gave the wrong letter positions (1, 5, 7, 9 instead of 1, 4, 7, 10). Final-answer-only evals can't catch this.
- **Expected answers need checking too:** I almost wrote the wrong expected answer for one question, which would have failed a correct model.
- **One run isn't enough:** outputs varied between runs even at temperature 0, so I report pass rates over 5 runs.

## Next steps

- Check the reasoning, not just the final answer
- Compare more models on the same test set