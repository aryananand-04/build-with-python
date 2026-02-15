import datetime as dt

import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy.oauth2 import SpotifyOAuth

import config

YEARS_AGO = 20
PAGE_URL = "https://www.billboard.com/charts/hot-100/"
SCOPE = "playlist-modify-private"
REDIRECT_URL = "http://localhost:8888/callback"


def get_past_date():
    today = dt.datetime.now().strftime("%Y-%m-%d").split("-")
    past_year = int(today[0]) - YEARS_AGO
    target_date = f"{past_year}-{today[1]}-{today[2]}"
    return target_date


def scrape_chart(target_date):
    page_url = PAGE_URL + target_date
    response = requests.get(url=page_url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    all_songs = soup.select(".chart-element__information .chart-element__information__song")
    all_artists = soup.select(".chart-element__information .chart-element__information__artist")
    songs = [song.get_text() for song in all_songs]
    artists = [artist.get_text() for artist in all_artists]
    return songs, artists


target_date = get_past_date()
songs, artists = scrape_chart(target_date)

oauth = SpotifyOAuth(scope=SCOPE, redirect_uri=REDIRECT_URL,
                     client_id=config.SPOTIFY_ID,
                     client_secret=config.SPOTIFY_SECRET,
                     show_dialog=True, cache_path="token.txt")
sp = spotipy.Spotify(auth_manager=oauth)

track_uris = []
for i in range(100):
    result = sp.search(q=f"track:{songs[i]} year:{target_date[:4]}", type="track")
    try:
        url = result["tracks"]["items"][0]["uri"]
    except IndexError:
        print(f"{songs[i]} by {artists[i]} doesn't seem to exist in Spotify.")
    else:
        track_uris.append(url)

user_id = sp.current_user()["id"]
playlist = sp.user_playlist_create(user=user_id, name=f"{target_date} Billboard 100", public=False)
result = sp.user_playlist_add_tracks(user=user_id, playlist_id=playlist["id"], tracks=track_uris)
