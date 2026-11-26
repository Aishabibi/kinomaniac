import contextlib
import io
import json
import os

import openai
from dotenv import load_dotenv

from kino import pick

load_dotenv()

with open("films.json", encoding="utf-8") as f:
    films = json.load(f)
with open("queries.json", encoding="utf-8") as f:
    queries = json.load(f)

client = openai.OpenAI(
    base_url=os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1"),
    api_key=os.environ.get("LLM_API_KEY", "ollama"),
    timeout=600,
    max_retries=0,
)
model = os.environ.get("LLM_MODEL", "qwen3.5:4b")


def log_rows():
    if not os.path.exists("calls.jsonl"):
        return []
    with open("calls.jsonl", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def passed(expect, outcome, ids):
    if not expect:
        return None
    ids = [str(i) for i in ids]
    if expect.get("no_match"):
        return outcome == "no_match"
    if outcome != "ok":
        return False
    must = expect.get("must", [])
    forbid = expect.get("forbid", [])
    if must and not any(m in ids for m in must):
        return False
    if any(x in ids for x in forbid):
        return False
    return True


start = len(log_rows())
outcomes = {}
with_expect = 0
passed_count = 0

for item in queries:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        outcome, ids = pick(client, model, item["query"], films)
    result = passed(item.get("expect"), outcome, ids)
    mark = "--" if result is None else ("PASS" if result else "FAIL")
    if result is not None:
        with_expect += 1
        passed_count += 1 if result else 0
    outcomes[outcome] = outcomes.get(outcome, 0) + 1
    print(f"{mark:4} {outcome:10} {ids} | {item['query']}")

new_rows = log_rows()[start:]
foreign = sum(len(r.get("rejected") or []) for r in new_rows)

print()
print("outcomes:", outcomes)
print("foreign ids caught by the check:", foreign)
print(f"queries with expectation passed: {passed_count} of {with_expect}")