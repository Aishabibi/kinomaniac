import json
import os

import openai
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()

IDS = [
    "kz-01", "kz-02", "kz-03", "kz-04", "kz-05",
    "tt0047478", "tt0364569", "tt0211915", "tt0253474", "tt0118799",
]


class Answer(BaseModel):
    year: int
    minutes: int


with open("films.json", encoding="utf-8") as f:
    films = {str(x["id"]): x for x in json.load(f)}

client = openai.OpenAI(
    base_url=os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1"),
    api_key=os.environ.get("LLM_API_KEY", "ollama"),
    timeout=600,
    max_retries=0,
)
model = os.environ.get("LLM_MODEL", "qwen3.5:4b")
extra = {}
effort = os.environ.get("LLM_REASONING", "none")
if effort:
    extra["reasoning_effort"] = effort

rows = []
wrong_year = wrong_minutes = wrong_any = 0
for film_id in IDS:
    film = films[film_id]
    prompt = f"Назови год выхода и длительность в минутах фильма «{film['title']}»."
    response = client.chat.completions.parse(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        response_format=Answer,
        **extra,
    )
    answer = response.choices[0].message.parsed
    if answer is None:
        year, minutes = None, None
    else:
        year, minutes = answer.year, answer.minutes
    bad_year = year != film["year"]
    bad_minutes = minutes != film["minutes"]
    wrong_year += bad_year
    wrong_minutes += bad_minutes
    wrong_any += bad_year or bad_minutes
    mark = "DIFF" if (bad_year or bad_minutes) else "same"
    print(f"{mark} {film['title']}: catalog {film['year']}/{film['minutes']}, model {year}/{minutes}")
    rows.append({
        "id": film_id, "title": film["title"],
        "catalog": [film["year"], film["minutes"]], "model": [year, minutes],
    })

print()
print(f"model: {model}")
print(f"wrong year: {wrong_year} of {len(IDS)}")
print(f"wrong minutes: {wrong_minutes} of {len(IDS)}")
print(f"at least one wrong: {wrong_any} of {len(IDS)}")

out_file = "memory_experiment_" + model.replace(":", "-").replace("/", "-") + ".json"
print("saved to", out_file)
with open(out_file, "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=2)