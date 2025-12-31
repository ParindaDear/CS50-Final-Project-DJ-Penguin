# DJ Penguin – Your Most Heart-Tuned DJ🐧🎧
### Video Demo:
[https://youtu.be/mVpoS6b4zJc?si=qWOWkosuemQZsvks](https://youtu.be/mVpoS6b4zJc?si=qWOWkosuemQZsvks)
### Description:
DJ Penguin is a command-line music recommendation system that learns user's music preferences from their listening history. The system retrieves song data from the iTunes API and stores user's liked songs in a CSV file, which is then used to improve future recommendations by suggesting songs that match the user's favorite genres and artists.

## Features
- **Learn user preferences:** DJ Penguin analyzes the user's listening history to understand favorite artists and genres.
- **Personalized recommendations:** Suggests songs based on the user's preferred artist or genre.
- **Instant playback:** Automatically opens the recommended song in the default web browser for immediate listening.
- **History tracking:** Records songs that the user likes into `history.csv` to improve future recommendations.
- **Command-line interface:** Easy to use CLI interface with a cute DJ Penguin character to present song recommendations.

## Project Structure
```
project/
│
├── history.csv
├── project.py
├── README.md
├── requirements.txt
└── test_project.py
```

## Dependencies
This project requires Python libraries `requests` and `cowsay`, listed in `requirements.txt`.
Install all dependencies at once using:
```
pip install -r requirements.txt
```

## How to run
```
python project.py
```

## Program Workflow
### 1️⃣ **main**
A core function that controls the overall program flow
1. Display a welcome message and introduce DJ Penguin to the user.
2. Receive the user’s name via the command-line interface.
3. Load all user listening history from the CSV file using the `load_history()` function.
4. Analyze the user’s preferred genre and artist using the `user_favorites()` function.
5. Select the song recommendation method based on the user type :
    - <ins>Old user</ins>: The program calls the `random_song_by()` function to randomly choose between the favorite genre or favorite artist and uses it to search for songs via the iTunes API.
    - <ins>New user</ins>: The program calls the `fetch_songs()` function to retrieve Top Songs from iTunes as recommendations.
6. After receiving the list of songs, the program randomly selects 1 song to recommend. It then uses the `webbrowser` module to open the song’s page in a web browser, allowing the user to listen immediately. The recommendation is also displayed through the DJ Penguin character (`cowsay`), which shows the song title and artist name.
7. Ask the user whether they like the recommended song and prompt for a `yes/no` response.
8. If the user answers yes, the program calls the `history_record()` function to save the song information into `history.csv` for future analysis and improved recommendations. If the user answers **no**, the song information is not saved.

### 2️⃣ **load_history()**
Loads all listening history from the `history.csv` by reading each row as a dictionary and storing the data in a list called `history`, which can be used by other functions.
If the history.csv file does not exist, the program handles it gracefully and treats the user as a new user without raising an error.

### 3️⃣ **user_favorites(name, history)**
Analyzes the listening history to determine the most preferred artist and genre. The function filters the history data to include only records that match the given `name`.
- <ins>No history is found</ins>: User is treated as a new user and the function returns None, None.
- <ins>History exists</ins>: It counts how many times each artist and genre appear, selects the most frequently listened artist and genre, and returns them as `fav_artist` and `fav_genre`

### 4️⃣ **random_song_by(fav_artist, fav_genre)**
Randomly selects a search method for returning users between `fav_artist` and `fav_genre` with equal probability (50:50). The selected value is then passed to the `fetch_songs()` function to retrieve a list of songs from the iTunes API, which is returned for further processing.

### 5️⃣ **fetch_songs(term=None)**
Retrieves song data from the `iTunes API` in two different cases.
- <ins>Term is provided:</ins> The function searches for songs on iTunes based on the given keyword (artist or genre) and collects up to 100 results, each containing trackName, artistName, genre, and trackUrl.
- <ins>No term is provided:</ins> The function fetches the Top 100 Songs from the iTunes RSS feed instead, using the same data structure, to recommend music for new users. The function then returns the complete list of songs for further random selection.

### 6️⃣ **history_record(name, song)**
Records listening history in the `history.csv` file. The function first checks whether the file already exists. If not, it creates the file and writes the header. It then saves the user name, track name, artist name, and genre of songs that receive a `yes` response. This history data is later used to analyze listening preferences and improve future music recommendations to better match preferred artists and genres.


## Reason for Design Choices
- **CSV for history:** Chosen to keep the project lightweight and beginner-friendly.
- **Random selection between artist and genre:** Because most people tends to enjoy songs based on either their favorite artist or their preferred genre.
- **Store only liked songs:** Record only songs the user approves to keep history relevant, concise, and easy to retrieve.


## References
- iTunes API:
[https://performance-partners.apple.com/search-api](https://performance-partners.apple.com/search-api)
