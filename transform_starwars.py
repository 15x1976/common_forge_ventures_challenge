import json
import os
import pandas as pd
from utils.logger import setup_logger

logger = setup_logger()


class DataValidator:
    """Performs validation checks on datasets to ensure data quality."""

    def validate_people(self, df: pd.DataFrame) -> pd.DataFrame:
        """Validate the 'people' dataset: drop rows with missing critical fields."""
        before_count = len(df)
        df = df.dropna(subset=["name"])
        after_count = len(df)
        logger.info(f"validate_people: removed {before_count - after_count} rows with missing names.")
        return df


class Transformer:
    """Handles data normalization and transformation into tabular format."""

    def transform_people(self, df: pd.DataFrame) -> pd.DataFrame:
        """Select and normalize columns for the 'people' dataset."""
        cols = ["name", "height", "mass", "gender"]
        df = df[cols]
        df.columns = [c.lower() for c in df.columns]
        logger.info("transform_people: normalized columns.")
        return df



def transform_starwars_data():
    """
    Loads raw JSON data from data/raw/people.json,
    normalizes it into a tabular structure,
    applies validation rules,
    and saves the curated result to data/curated/people_curated.csv.
    """
    input_path = "data/raw/people.json"
    output_path = "data/curated/people_curated.csv"
    os.makedirs("data/curated", exist_ok=True)

    if not os.path.exists(input_path):
        logger.error(f"Raw file not found: {input_path}")
        return None

    logger.info("Loading raw Star Wars data...")
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
    except Exception as e:
        logger.error(f"Error loading JSON file: {e}")
        return None

    df = pd.json_normalize(raw_data)
    logger.info(f"Loaded {len(df)} records from raw file.")

    transformer = Transformer()
    validator = DataValidator()

    # Apply transformations
    df = transformer.transform_people(df)
    # Apply validation rules
    df = validator.validate_people(df)

    # Convert numeric columns
    df["height"] = pd.to_numeric(df["height"], errors="coerce")
    df["mass"] = pd.to_numeric(df["mass"], errors="coerce")

    # Log missing values
    missing_summary = df.isna().sum()
    for col, count in missing_summary.items():
        if count > 0:
            logger.warning(f"Column '{col}' has {count} missing values.")

    # Save curated data
    try:
        df.to_csv(output_path, index=False)
        logger.info(f"Curated dataset saved successfully at {output_path}")
    except Exception as e:
        logger.error(f"Error saving curated CSV: {e}")
        return None

    logger.info(f"Transformation complete. Records processed: {len(df)}")
    return df


if __name__ == "__main__":
    logger.info("Starting transformation step...")
    transform_starwars_data()
