Spotify Song Popularity Finder

Spotify Song Popularity Finder is a Python-based interactive tool that allows users to explore and predict the popularity of songs and artists on Spotify. Functioning like a chatbot, it provides detailed song information and lets users navigate through an artist’s catalog efficiently.

Features

Interactive Chatbot Interface: Enter song names or artist names to explore their popularity and related information.

Song Popularity Insights: Displays popularity, album, release date, explicit content flag, and duration.

Artist Mode: Browse top tracks for an artist, view more tracks, or access all tracks in the dataset.

Flexible Search: Search by full or partial song names, numbers in lists, or request more results dynamically.

User-Friendly Commands: Supports commands like more <number>, all, reset, back, and end for seamless navigation.

Data Cleaning & Normalization: Handles missing data, trims whitespace, and standardizes case for robust searches.

How It Works

The program loads a CSV dataset of Spotify songs with metadata and popularity scores.

Users input either a song name or an artist name.

If a song is entered, it shows detailed information.

If an artist is entered, the chatbot enters “artist mode,” displaying the top tracks and allowing exploration of more songs.

The chatbot responds dynamically to commands like viewing more songs, accessing all tracks, or resetting the search.

Tech Stack

Python – core programming language

Pandas – data processing and manipulation

CSV Dataset – contains song metadata, popularity, and artist information

Usage

Clone the repository:

git clone <repository-url>

Install dependencies:

pip install pandas

Ensure your CSV dataset (spotify_data clean.csv) is in the project folder.

Run the program:

python main.py

Follow the on-screen instructions to search for songs or artists.

Example Commands

Search by song name: Shape of You

Search by artist name: Ed Sheeran

Show more tracks: more 10

Show all tracks: all

Reset program: reset

Exit program: end or fund
