# Spotify Song Popularity Finder

**Spotify Song Popularity Finder** is an interactive Python tool that allows users to explore and predict the popularity of songs and artists on Spotify. It works like a chatbot and provides detailed song and artist information.

---

## Features
| Feature | Description |
|---------|-------------|
| Interactive Chatbot Interface | Enter a song or artist name to explore popularity and related information. |
| Song Popularity Insights | Displays popularity score, album, release date, explicit content flag, and song duration. |
| Artist Mode | Browse an artist's top tracks, view more tracks, or access all tracks in the dataset. |
| Flexible Search | Search by full or partial song names, numbers in lists, or request more results dynamically. |
| User-Friendly Commands | Supports commands like `more <number>`, `all`, `reset`, `back`, `end` for smooth navigation. |
| Data Cleaning & Normalization | Handles missing data, trims whitespace, and standardizes case for robust searches. |

---

## How It Works
1. The program loads a CSV dataset containing song metadata and popularity scores.  
2. Users input either a song name or an artist name.  
3. If a song is entered, it shows detailed information.  
4. If an artist is entered, the chatbot enters “artist mode,” displaying top tracks and allowing exploration of more songs.  
5. The chatbot responds dynamically to commands like viewing more songs, accessing all tracks, or resetting the search.

---

## Tech Stack
| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Pandas | Data processing and manipulation |
| CSV Dataset | Contains song metadata, popularity, and artist information |

---

## Installation
1. Clone the repository:
```bash
git clone https://github.com/m1leader19/Predicting-Spotify-Song-Popularity.git
```

2. Install dependencies:
```bash
pip install pandas
```
Place your CSV dataset (spotify_data clean.csv) in the project folder.

3. Run the program:
```bash 
python main.py
```
Example Commands

Search for a song: `Shape of You`

Search for an artist: `Ed Sheeran`

Show more tracks: `more 10`

Show all tracks: `all`

Reset the program: `reset`

Exit the program: `end or fund`
