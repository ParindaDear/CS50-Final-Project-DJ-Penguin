import csv
import random
import requests
import os
import cowsay
import webbrowser

def main():
    print("🎧────────────────────────────────────")
    print(" Hi! I'm DJ Penguin🐧- Your most heart-tuned DJ")
    print(" Bringing your favorite tunes to you! ♡")
    print("────────────────────────────────────🎧")

    name = input("What should I call you?: ").strip()

    history = load_history()
    fav_artist, fav_genre = user_favorites(name, history)
    if fav_artist or fav_genre:
        songs = random_song_by(fav_artist, fav_genre)
    else:
        songs = fetch_songs()

    song = random.choice(songs)

    cowsay.tux(
        f'I would recommend "{song["trackName"]}" - {song["artistName"]}\n'
        f'Enjoy the music, {name}! ♡'
    )

    try:
        webbrowser.open(song["trackUrl"])
    except:
        print(f"Could not open browser automatically. Please visit: {song['trackUrl']}")

    like = input(f"Do you like this song, {name}? (yes/no): ").strip().lower()
    if like in ["yes", "y"]:
        history_record(name, song)

def load_history():
    history = []
    try:
        with open("history.csv") as file:
            reader = csv.DictReader(file)
            for row in reader:
                history.append(row)
    except FileNotFoundError:
        pass
    return history

def user_favorites(name, history):
    user_history = []
    for h in history:
        if h["name"] == name:
            user_history.append(h)
    if not user_history:
        return None, None

    artist_count = {}
    genre_count = {}

    for h in user_history:
        artist = h["artistName"]
        genre =  h["genre"]

        if artist in artist_count:
            artist_count[artist] += 1
        else:
            artist_count[artist] = 1

        if genre in genre_count:
            genre_count[genre] += 1
        else:
            genre_count[genre] = 1

    fav_artist = max(artist_count, key=artist_count.get)
    fav_genre = max(genre_count, key=genre_count.get)

    return fav_artist, fav_genre

def random_song_by(fav_artist, fav_genre):
    choices = []
    if fav_artist:
        choices.append(("artist", fav_artist))
    if fav_genre:
        choices.append(("genre", fav_genre))

    feature, value = random.choice(choices)
    return fetch_songs(value)

def fetch_songs(term=None):
    if term:
        response = requests.get(f"https://itunes.apple.com/search?entity=song&limit=100&term={term}")
        data = response.json()
        songs = []
        for song in data.get("results", []):
            songs.append({
                "trackName": song.get("trackName"),
                "artistName": song.get("artistName"),
                "genre": song.get("primaryGenreName"),
                "trackUrl": song.get("trackViewUrl")
            })
        return songs
    else:
        response = requests.get("https://itunes.apple.com/us/rss/topsongs/limit=100/json")
        data = response.json()
        songs = []
        for song in data["feed"]["entry"]:
            songs.append({
                "trackName": song["im:name"]["label"],
                "artistName": song["im:artist"]["label"],
                "genre": song["category"]["attributes"]["label"],
                "trackUrl": song["link"][0]["attributes"]["href"]
            })
        return songs

def history_record(name, song):
    file_exists = os.path.isfile("history.csv")
    with open("history.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "trackName", "artistName", "genre"])
        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "name": name,
            "trackName": song["trackName"],
            "artistName": song["artistName"],
            "genre": song["genre"]
        })

if __name__ == "__main__":
    main()
