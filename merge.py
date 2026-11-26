import json
from descriptions import DESCRIPTIONS

omdb = json.load(open("films_omdb.json", encoding="utf-8"))
kz = json.load(open("films_kz_example.json", encoding="utf-8"))

films = []
for f in omdb:
    description = DESCRIPTIONS.get(f["id"])
    if description is None:
        print("NO DESCRIPTION:", f["id"], f["title"])
        continue
    del f["plot_en"]
    f["description"] = description
    films.append(f)

films += kz

ids = [f["id"] for f in films]
assert len(ids) == len(set(ids)), "duplicate ids"

with open("films.json", "w", encoding="utf-8") as out:
    json.dump(films, out, ensure_ascii=False, indent=2)

print("films.json:", len(films), "films")