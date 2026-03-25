from pathlib import Path
from urllib.request import urlretrieve

import feedparser
from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive

import config

RSS_BEGINNERS = "https://nihongoconteppei.com/feed/podcast/"
RSS_INTERMED = "http://teppeisensei.com/index20.rdf"
RSS_TEPPNORI = "https://teppeinorikojapanese.com/feed/podcast/"
RSS_NORIKO = "https://anchor.fm/s/1380f800/podcast/rss"


def find_last_ep(folder):
    path = Path(folder)
    file_list = [p for p in path.glob("*.mp3")]
    last_file = str(file_list[len(file_list) - 1])
    return int(last_file[-7:-4])


def get_new_episodes(rss_url, last_ep, is_intermed=False):
    new_eps = []
    feed = feedparser.parse(rss_url)
    newest_link = feed.entries[0].enclosures[0].get("href")

    if is_intermed:
        newest_ep = int(newest_link[63:66])
    else:
        newest_link = newest_link.replace("-1.mp3", ".mp3")
        newest_ep = int(newest_link[-7:-4])

    if newest_ep > last_ep:
        for i in range(0, newest_ep - last_ep):
            new_eps.append(feed.entries[i].enclosures[0].get("href"))

    new_eps.sort()
    return new_eps


def download_episodes(ep_list, is_intermed=False, is_teppnori=False):
    for file in ep_list:
        if is_intermed:
            filename = f"{str(file)[41:66]}.mp3"
            target = config.FOLDER_INTERMED + filename
        elif is_teppnori:
            file = file.replace("-1.mp3", ".mp3")
            filename = f"{str(file)[-19:-4]}.mp3"
            target = config.FOLDER_TEPPNORI + filename
        else:
            filename = f"{str(file)[-27:-4]}.mp3"
            target = config.FOLDER_BEGINNERS + filename

        urlretrieve(file, target)
        print(f"Downloaded {filename}")
        upload_episode(filename, is_intermed, is_teppnori)
        print(f"Uploaded {filename}")


def upload_episode(file_name, is_intermed, is_teppnori):
    if is_intermed:
        source_file = config.FOLDER_INTERMED + file_name
        folder_id = config.UPLOAD_INTERMED
    elif is_teppnori:
        source_file = config.FOLDER_TEPPNORI + file_name
        folder_id = config.UPLOAD_TEPPNORI
    else:
        source_file = config.FOLDER_BEGINNERS + file_name
        folder_id = config.UPLOAD_BEGINNERS

    file = drive.CreateFile({"title": file_name, "mimeType": "audio/mpeg", "parents": [{"id": folder_id}]})
    file.SetContentFile(source_file)
    file.Upload()


def main():
    beginners_list = get_new_episodes(RSS_BEGINNERS, find_last_ep(config.FOLDER_BEGINNERS))
    if len(beginners_list) > 0:
        download_episodes(beginners_list)
    else:
        print("No new beginners episodes found.")

    intermed_list = get_new_episodes(RSS_INTERMED, find_last_ep(config.FOLDER_INTERMED), is_intermed=True)
    if len(intermed_list) > 0:
        download_episodes(intermed_list, is_intermed=True)
    else:
        print("No new intermed episodes found.")

    teppnori_list = get_new_episodes(RSS_TEPPNORI, find_last_ep(config.FOLDER_TEPPNORI))
    if len(teppnori_list) > 0:
        download_episodes(teppnori_list, is_teppnori=True)
    else:
        print("No new Teppei & Noriko episodes found.")


gauth = GoogleAuth()
gauth.LocalWebserverAuth()
drive = GoogleDrive(gauth)

if __name__ == "__main__":
    main()
