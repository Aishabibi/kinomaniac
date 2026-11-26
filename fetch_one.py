import os
import httpx
from dotenv import load_dotenv
from convert import convert

load_dotenv()
key = os.environ["OMDB_API_KEY"]

ids = ["tt1375666", "tt0000000000", "tt0816692"]

for imdb_id in ids:
    response = httpx.get("https://www.omdbapi.com/", params={"apikey": key, "i": imdb_id})
    data = response.json()

    if data.get("Response") != "True":
        print("SKIPPED:", data.get("Error"))
        continue

    film = convert(data)                    
    if film is None:                        
        continue                       
    print(film)                    