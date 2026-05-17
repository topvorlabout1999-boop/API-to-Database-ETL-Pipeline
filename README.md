# API to Database ETL Pipeline

A Python data engineering project that extracts cryptocurrency price data from an API, transforms it into a clean table format, loads it into a SQLite database, and exports the stored data to CSV.

## Features

- Extract crypto price data from CoinGecko API
- Transform JSON data into pandas DataFrame
- Load clean data into SQLite database
- Prevent duplicate records
- Export database records to CSV
- Modular ETL project structure

## Technologies Used

- Python
- Requests
- Pandas
- SQLite
- CSV
- ETL

## Project Structure

```text
api-etl-pipeline/
│
├── main.py
├── extractor.py
├── transformer.py
├── loader.py
├── config.py
├── requirements.txt
├── README.md
│
├── data/
├── database/
└── logs/