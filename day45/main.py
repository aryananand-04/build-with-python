import requests
from bs4 import BeautifulSoup

PAGE_URL = "https://www.empireonline.com/movies/features/best-movies-2/"
TEXT_FILE = "./movies.txt"


def fetch_entries():
    response = requests.get(url=PAGE_URL)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    all_entries = soup.find_all(name="h3", class_="title")
    return all_entries


def rank_entries(entries):
    position = 1
    ranked_text = ""
    for entry in entries[::-1]:
        line = entry.get_text()
        for i in range(1, 4):
            if line[i:i+2] == ": ":
                char_list = list(line)
                char_list[i] = ")"
                line = "".join(char_list)
        try:
            title = line.split(') ')[1]
        except IndexError:
            title = line
        ranked_text += f"{position}) {title}\n"
        position += 1
    return ranked_text


def write_file(text):
    with open(file=TEXT_FILE, mode="w", encoding="ISO-8859-1") as f:
        f.write(text)


movie_list = rank_entries(fetch_entries())
write_file(movie_list)
