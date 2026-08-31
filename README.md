# Crypto Price ETL Pipeline

A Python data pipeline that extracts live cryptocurrency prices from the CoinGecko API, transforms them into a clean format, and loads them into a PostgreSQL database — designed to run automatically on a daily schedule.

## What it does

- **Extract**: pulls current Bitcoin and Ethereum prices (in USD) from the CoinGecko public API
- **Transform**: reshapes the nested API response into simple, flat records
- **Load**: inserts each record into a PostgreSQL table, building a historical price dataset over time

## Tech stack

- Python 3
- `requests` — API calls
- `psycopg2` — PostgreSQL connectivity
- PostgreSQL — data storage
- `python-dotenv` — secrets management
- Python `logging` — execution tracking
- Git & GitHub — version control

## Architecture

CoinGecko API → Extract (requests) → Transform (Python) → Load (PostgreSQL) → scheduled weekly

## Key engineering practices

- Credentials stored in a `.env` file, excluded from version control
- All pipeline runs logged with timestamps to `pipeline.log`
- Errors caught and logged instead of crashing silently
- Runs unattended on a schedule (no manual intervention required)

## How to run it

1. Clone this repository
2. Create a virtual environment and install dependencies from the imports in `pipeline.py`
3. Create a `.env` file with your own database credentials (see `pipeline.py` for required variable names)
4. Run `python pipeline.py`