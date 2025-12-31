from project import load_history, user_favorites, random_song_by, fetch_songs, history_record
import csv
import os

def test_load_history(tmp_path):
    os.chdir(tmp_path)
    with open("history.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "trackName", "artistName", "genre"])
        writer.writeheader()
        writer.writerow({"name":"Sarah", "trackName": "Style", "artistName": "Taylor Swift", "genre": "Pop"})

    history = load_history()
    assert len(history) == 1
    assert history[0]["name"] == "Sarah"
    assert history[0]["trackName"] == "Style"
    assert history[0]["artistName"] == "Taylor Swift"
    assert history[0]["genre"] == "Pop"

def test_user_favorites():
    history = [
        {"name":"Alice","trackName":"...Baby One More Time","artistName":"Britney Spears","genre":"Pop"},
        {"name":"Alice","trackName":"Oops!…I Did It Again","artistName":"Britney Spears","genre":"Pop"},
        {"name":"Alice","trackName":"Sk8er Boi","artistName":"Avril Lavigne","genre":"Rock"}
    ]

    fav_artist, fav_genre = user_favorites("Alice", history)
    assert fav_artist == "Britney Spears"
    assert fav_genre == "Pop"

    fav_artist, fav_genre = user_favorites("Lucas", history)
    assert fav_artist == None
    assert fav_genre == None

def test_random_song_by():
    songs = random_song_by("Lady Gaga", "Pop")
    assert isinstance(songs, list)
    assert len(songs) == 100

def test_fetch_songs():
    songs = fetch_songs("Pop")
    assert isinstance(songs, list)
    assert len(songs) == 100

    song = songs[0]
    assert "trackName" in song
    assert "artistName" in song
    assert "genre" in song
    assert "trackUrl" in song

def test_history_record(tmp_path):
    os.chdir(tmp_path)
    song = {"trackName":"So Yesterday","artistName":"Hilary Duff","genre":"Pop"}
    history_record("Maxie", song)

    with open("history.csv") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        assert len(rows) == 1
        assert rows[0]["name"] == "Maxie"
        assert rows[0]["trackName"] == "So Yesterday"
        assert rows[0]["artistName"] == "Hilary Duff"
        assert rows[0]["genre"] == "Pop"
