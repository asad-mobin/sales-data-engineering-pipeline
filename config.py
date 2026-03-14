import os
from dotenv import load_dotenv

load_dotenv()

POSTGRES_CONFIG = {
    "host": os.getenv("POSTGRES_HOST"),
    "post": os.getenv("POSTGRES_PORT"),
    "dbname": os.getenv("POSTGRES_DB"),
    "user": os.getenv("POSTGRES_USER"),
    "password": os.getenv("POSTGRES_PASSWORD"),
}

PARQUET_PATH = os.gateenv("PARQUET_PATH")
TABLE_NAME = "products"
RAW_DATA_PATH = os.getenv("RAW_DATA_PATH")
