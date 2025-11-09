import os
import pandas as pd
from openai import OpenAI
from utils.logger import setup_logger

logger = setup_logger()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def enrich_starwars_data():
    """
    Loads curated Star Wars data,
    sends a single batched prompt to OpenAI to classify each character
    as belonging to 'Rebellion', 'Empire', or 'None',
    then merges and saves the enriched data.
    """
    input_path = "data/curated/people_curated.csv"
    output_path = "data/enriched/people_enriched.csv"
    os.makedirs("data/enriched", exist_ok=True)

    if not os.path.exists(input_path):
        logger.error(f"Curated file not found: {input_path}")
        return None

    df = pd.read_csv(input_path)
    names = df["name"].dropna().tolist()
    joined_names = "\n".join(names)

    logger.info("Requesting character classification from OpenAI...")
    prompt = (
        "Classify each Star Wars character as belonging to the 'Rebellion', 'Empire', or 'None'. "
        "Respond with one line per name in the format: name|affiliation\n\n"
        f"{joined_names}"
    )

    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a data enrichment assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        response_text = completion.choices[0].message.content.strip()
        logger.info("OpenAI response received successfully.")
    except Exception as e:
        logger.error(f"Error during OpenAI enrichment: {e}")
        return None

    # Parse OpenAI response into dictionary
    enriched_dict = {}
    for line in response_text.split("\n"):
        if "|" in line:
            name, affiliation = line.split("|", 1)
            enriched_dict[name.strip()] = affiliation.strip()

    # Merge enrichment results
    df["affiliation"] = df["name"].map(enriched_dict)

    try:
        df.to_csv(output_path, index=False)
        logger.info(f"Enriched dataset saved successfully at {output_path}")
    except Exception as e:
        logger.error(f"Error saving enriched CSV: {e}")
        return None

    logger.info(f"Enrichment complete. Records processed: {len(df)}")
    return df


if __name__ == "__main__":
    logger.info("Starting enrichment step...")
    enrich_starwars_data()
