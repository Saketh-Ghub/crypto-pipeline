import os
from dotenv import load_dotenv

load_dotenv()

import logging

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

import requests

url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"

try:
    response = requests.get(url)
    data = response.json()
    logging.info(f"Raw data: {data}")
except Exception as e:
    logging.error(f"Failed to fetch data from API: {e}")

prices = {
    "bitcoin": data["bitcoin"]["usd"],
    "ethereum": data["ethereum"]["usd"]
}
logging.info(f"Transformed prices: {prices}")

import psycopg2

try:
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )

    cur = conn.cursor()

    for coin, price in prices.items():
        cur.execute(
            "INSERT INTO crypto_prices (coin, price_usd) VALUES (%s, %s)",
            (coin, price)
        )

    conn.commit()

    cur.close()
    conn.close()

    logging.info("Data loaded into the database successfully")
except Exception as e:
    logging.error(f"Failed to load data into the database: {e}")