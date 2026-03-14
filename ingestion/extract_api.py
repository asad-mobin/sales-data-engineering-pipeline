import requests 
import json
import os
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"


)
URL = "https://fakestoreapi.com/products"
OUTPUT_PATH =  "data/raw/products.json"

def extract():
    logging.info("Starting Extraction..")
    try:
        response = requests.get(URL)
        response.raise_for_status()
        data = response.json()
        logging.info("API Data fetched successfully")
    except Exception as e:
        logging.error(f"Extraction Failed: {e}")
        raise

    os.makedirs("data/raw", exist_ok=True)

    with open(OUTPUT_PATH, "w") as f:
        json.dump(data, f)

    logging.info("Extraction Completed")

if __name__=="__main__":
    extract()