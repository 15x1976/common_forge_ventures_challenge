import requests
import json
import os
from utils.logger import setup_logger

logger = setup_logger()

def extract_starwars_data():
    """
    Extracts Star Wars character data from the SWAPI API
    and saves the raw JSON to data/raw/people.json
    """
    base_url = "https://swapi.dev/api/people/"
    all_people = []
    os.makedirs("data/raw", exist_ok=True)

    logger.info("Starting data extraction from SWAPI...")

    next_url = base_url
    while next_url:
        try:
            response = requests.get(next_url, timeout=10)
            response.raise_for_status()
            data = response.json()
            all_people.extend(data["results"])
            next_url = data.get("next")
            logger.info(f"Fetched page successfully: {next_url}")
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching data from {next_url}: {e}")
            break

    output_path = "data/raw/people.json"
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(all_people, f, indent=4, ensure_ascii=False)
        logger.info(f"Data successfully saved to {output_path}")
    except Exception as e:
        logger.error(f"Error saving JSON file: {e}")

    logger.info(f"Total characters extracted: {len(all_people)}")
    return all_people


if __name__ == "__main__":
    logger.info("Extracting data...")
    extract_starwars_data()
