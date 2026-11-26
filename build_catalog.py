import json
import os
import httpx
from dotenv import load_dotenv
from convert import convert

load_dotenv()
key = os.environ["OMDB_API_KEY"]

ids = [
    "tt1375666", "tt0816692", "tt0111161", "tt0068646", "tt0468569",
    "tt0109830", "tt0120689", "tt0110912", "tt0133093", "tt0114369",
    "tt0102926", "tt0114814", "tt0047478", "tt0245429", "tt0119217",
    "tt0118799", "tt0253474", "tt0361748", "tt0172495", "tt0482571",
    "tt0209144", "tt0364569", "tt6751668", "tt0211915", "tt0338013",
    "tt0266543", "tt0114709", "tt0910970", "tt0073486", "tt0088763",
    "tt1853728", "tt0120815", "tt0407887", "tt0317248", "tt0382932",
    "tt0388795", "tt0167404", "tt0120382", "tt0099685", "tt0050083",
    "tt0062622", "tt0081505", "tt0090605", "tt0396269", "tt0107156",
    "tt0120338", "tt0034583", "tt0099785", "tt0107048", "tt0259446",
    "tt0332280",
]

omdb_films = []
for imdb_id in ids:
    response = httpx.get("https://www.omdbapi.com/", params={"apikey": key, "i": imdb_id})
    data = response.json()
    if data.get("Response") != "True":
        print("SKIPPED:", imdb_id, data.get("Error"))
        continue
    film = convert(data)
    if film is None:
        continue
    omdb_films.append(film)
    print(film["id"], film["title"], film["year"])

with open("films_omdb.json", "w", encoding="utf-8") as f:
    json.dump(omdb_films, f, ensure_ascii=False, indent=2)

print("saved", len(omdb_films), "films")