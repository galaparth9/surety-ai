import time
from openai import OpenAI

client = OpenAI()


def ask_llm(question, context):
    start = time.time()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Answer only from context"},
            {"role": "user", "content": f"{context}\n\nQ: {question}"}
        ]
    )

    latency = (time.time() - start) * 1000

    usage = response.usage
    tokens = usage.total_tokens

    # 💰 Cost estimation (example)
    cost = tokens * 0.00000015  # adjust per pricing

    return response, tokens, cost, latency
