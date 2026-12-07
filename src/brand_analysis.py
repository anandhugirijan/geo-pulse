
import json
import re

from src.context_analysis import is_valid_brand_context
from src.text_cleaning import clean_response_text


# Load brands from the selected project's JSON file
def load_brands(brands_file):

    with open(brands_file, "r", encoding="utf-8") as file:
        return json.load(file)


# Function to analyse brand mentions
def analyse_brands(text, brands):

    text = clean_response_text(text)

    results = []

    for brand, aliases in brands.items():

        aliases = sorted(
            aliases,
            key=len,
            reverse=True
        )

        if not aliases:
            continue

        pattern = r"\b(?:" + "|".join(
            re.escape(alias) for alias in aliases
        ) + r")\b"

        matches = list(
            re.finditer(
                pattern,
                text,
                re.IGNORECASE
            )
        )

        matches = [
            match for match in matches
            if is_valid_brand_context(text, match)
        ]

        if matches:

            results.append({
                "brand": brand,
                "mentions": len(matches),
                "first_position": matches[0].start()
            })

    results.sort(
        key=lambda item: item["first_position"]
    )

    for rank, item in enumerate(results, start=1):

        item["rank"] = rank

    return results
