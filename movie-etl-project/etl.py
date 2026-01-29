
import pandas as pd
import sqlite3
import requests
import time

API_KEY = ba6f15f5
DB_NAME = "movies.db"

def get_omdb_data(title):
    url = f"http://www.omdbapi.com/?t={title}&apikey={API_KEY}"
    response = requests.get(url)
    data = response.json()
    if data.get("Response") == "True":
        return data.get("Director"), data.get("Plot"), data.get("Year")
    return None, None, None

def main():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Create tables
    with open("schema.sql") as f:
        cursor.executescript(f.read())

    movies = pd.read_csv("movies.csv")
    ratings = pd.read_csv("ratings.csv")

    for _, row in movies.iterrows():
        director, plot, year = get_omdb_data(row["title"].split("(")[0])
        time.sleep(0.2)  # avoid API limit

        cursor.execute("""
            INSERT OR IGNORE INTO movies 
            (movie_id, title, release_year, genres, director, plot)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            row["movieId"],
            row["title"],
            year,
            row["genres"],
            director,
            plot
        ))

    for _, row in ratings.iterrows():
        cursor.execute("""
            INSERT INTO ratings (movie_id, rating, timestamp)
            VALUES (?, ?, ?)
        """, (
            row["movieId"],
            row["rating"],
            row["timestamp"]
        ))

    conn.commit()
    conn.close()
    print("ETL Pipeline completed successfully!")

if __name__ == "__main__":
    main()