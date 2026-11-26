GENRES = {
    "Action": "боевик", "Adventure": "приключения", "Animation": "мультфильм",
    "Biography": "биография", "Comedy": "комедия", "Crime": "криминал",
    "Documentary": "документальный", "Drama": "драма", "Family": "семейный",
    "Fantasy": "фэнтези", "Film-Noir": "нуар", "History": "исторический",
    "Horror": "ужасы", "Music": "музыка", "Musical": "мюзикл",
    "Mystery": "детектив", "Romance": "мелодрама", "Sci-Fi": "фантастика",
    "Sport": "спортивный", "Thriller": "триллер", "War": "военный",
    "Western": "вестерн",
}

COUNTRIES = {
    "United States": "США", "United Kingdom": "Великобритания",
    "Kazakhstan": "Казахстан", "Russia": "Россия", "Soviet Union": "СССР",
    "France": "Франция", "Germany": "Германия", "Italy": "Италия",
    "Spain": "Испания", "Japan": "Япония", "South Korea": "Южная Корея",
    "China": "Китай", "Hong Kong": "Гонконг", "India": "Индия",
    "Canada": "Канада", "Australia": "Австралия", "New Zealand": "Новая Зеландия",
    "Mexico": "Мексика", "Brazil": "Бразилия", "Sweden": "Швеция",
    "Denmark": "Дания", "Poland": "Польша", "Ireland": "Ирландия",
    "Malta": "Мальта", "Morocco": "Марокко", "Taiwan": "Тайвань",
}

LANGUAGES = {
    "English": "английский", "Russian": "русский", "Kazakh": "казахский",
    "French": "французский", "German": "немецкий", "Spanish": "испанский",
    "Italian": "итальянский", "Japanese": "японский", "Korean": "корейский",
    "Mandarin": "китайский", "Cantonese": "кантонский", "Hindi": "хинди",
    "Latin": "латынь", "Hungarian": "венгерский", "Czech": "чешский",
    "Portuguese": "португальский", "Hebrew": "иврит", "Yiddish": "идиш",
    "Swedish": "шведский", "Greek": "греческий",
}


def translate_list(text, table, imdb_id):
    result = []
    for word in text.split(", "):
        russian = table.get(word)
        if russian is None:
            print("WARNING: unknown word", word, "in", imdb_id)
        else:
            result.append(russian)
    return result


def convert(data):
    if data["Runtime"] == "N/A" or data["Year"] == "N/A":
        print("WARNING: no runtime or year for", data["imdbID"])
        return None
    imdb_id = data["imdbID"]
    return {
        "id": imdb_id,
        "title": data["Title"],
        "year": int(data["Year"]),
        "minutes": int(data["Runtime"].split()[0]),
        "genres": translate_list(data["Genre"], GENRES, imdb_id),
        "countries": translate_list(data["Country"], COUNTRIES, imdb_id),
        "languages": translate_list(data["Language"], LANGUAGES, imdb_id),
        "plot_en": data["Plot"],
        "source": "https://www.imdb.com/title/" + imdb_id + "/",
    }