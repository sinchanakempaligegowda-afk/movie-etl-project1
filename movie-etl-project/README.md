# Movie Data Engineering Pipeline

## Overview
This project builds a simple ETL pipeline that ingests movie data from CSV files,
enriches it using the OMDb API, stores it in a relational database, and answers
analytical questions using SQL.

## Tech Stack
- Python
- SQLite
- Pandas
- Requests

## Setup Instructions
1. Install dependencies:
   pip install pandas requests

2. Download MovieLens dataset:
   https://grouplens.org/datasets/movielens/latest/

3. Get OMDb API key:
   http://www.omdbapi.com/

4. Run the pipeline:
   python etl.py

## Design Choices
- SQLite chosen for simplicity and portability
- Separate tables for movies and ratings
- API errors handled gracefully by skipping missing data

## Challenges
- Movie title mismatch with OMDb API
- API rate limits handled using delays

## Improvements
- Add retry logic for API calls
- Normalize genres into separate table
- Use PostgreSQL for production scaling