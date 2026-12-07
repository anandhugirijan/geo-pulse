
import pandas as pd

from src.brand_analysis import analyse_brands


def calculate_metrics(df, brands):

    results = []

    # Analyse each response once
    analysed_responses = [
        analyse_brands(response, brands)
        for response in df["response"]
    ]

    # Calculate total mentions across all tracked brands
    all_mentions = sum(
        item["mentions"]
        for response in analysed_responses
        for item in response
    )

    # Calculate metrics for each brand
    for brand in brands:

        total_mentions = 0
        responses_with_brand = 0
        positions = []

        for response in analysed_responses:

            for item in response:

                if item["brand"] == brand:

                    total_mentions += item["mentions"]
                    responses_with_brand += 1
                    positions.append(item["rank"])

        visibility = (
            responses_with_brand / len(df) * 100
            if len(df) > 0 else 0
        )

        share_of_voice = (
            total_mentions / all_mentions * 100
            if all_mentions > 0 else 0
        )

        average_position = (
            sum(positions) / len(positions)
            if positions else None
        )

        results.append({
            "Brand": brand,
            "Total Mentions": total_mentions,
            "Responses with Brand": responses_with_brand,
            "Visibility (%)": round(visibility, 2),
            "Share of Voice (%)": round(share_of_voice, 2),
            "Average Position": (
                round(average_position, 2)
                if average_position is not None
                else None
            )
        })

    return pd.DataFrame(results)
