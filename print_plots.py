import json

films = json.load(open("films_omdb.json", encoding="utf-8"))
for f in films:
    print(f["id"], "|", f["plot_en"])