import json
from collections import Counter

# USD per 1M tokens. Check your model's current price and edit these two numbers.
PRICE_IN = 0.15
PRICE_OUT = 0.60

with open("calls.jsonl", encoding="utf-8") as f:
    rows = [json.loads(line) for line in f if line.strip()]

outcomes = Counter(r["outcome"] for r in rows)
tokens_in = sum((r.get("usage") or {}).get("prompt_tokens") or 0 for r in rows)
tokens_out = sum((r.get("usage") or {}).get("completion_tokens") or 0 for r in rows)
cost = tokens_in / 1e6 * PRICE_IN + tokens_out / 1e6 * PRICE_OUT
seconds = sum(r.get("seconds") or 0 for r in rows)

print("calls:", len(rows))
for name, count in outcomes.most_common():
    print(f"  {name}: {count}")
print("tokens in:", tokens_in, "| tokens out:", tokens_out)
print(f"cost: ${cost:.4f} total, ${cost / max(len(rows), 1):.5f} per call")
print(f"average seconds: {seconds / max(len(rows), 1):.1f}")