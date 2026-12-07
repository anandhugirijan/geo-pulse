
import re

import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from src.brand_analysis import analyse_brands
from src.text_cleaning import clean_response_text

# Initialise the sentiment engine
analyzer = SentimentIntensityAnalyzer()


# Classify sentiment
def classify_sentiment(score):

    if score >= 0.05:
        return "Positive"

    elif score <= -0.05:
        return "Negative"

    else:
        return "Neutral"


# Analyse sentiment around brand mentions
def analyse_sentiment(df, brands):

    results = []

    for index, row in df.iterrows():

        response = clean_response_text(row["response"])

        # Split response into sentences and contrasting clauses
        sentences = re.split(
            r"(?<=[.!?])\s+|\n+|;\s*",
            response
        )

        contexts = []

        for sentence in sentences:

            parts = re.split(
                r",?\s+\b(?:but|whereas|while|however)\b\s+",
                sentence,
                flags=re.IGNORECASE
            )

            # Split only when every clause identifies a brand
            if len(parts) > 1 and all(
                analyse_brands(part, brands)
                for part in parts
            ):
                contexts.extend(parts)
            else:
                contexts.append(sentence)

        sentences = contexts

        for sentence in sentences:

            sentence = sentence.strip()

            if not sentence:
                continue

            detected_brands = analyse_brands(
                sentence,
                brands
            )

            if detected_brands:

                score = analyzer.polarity_scores(
                    sentence
                )["compound"]

                sentiment = classify_sentiment(score)

                for item in detected_brands:

                    results.append({
                        "Response ID": index,
                        "Date": row["date"],
                        "Platform": row["platform"],
                        "Prompt": row["prompt"],
                        "Brand": item["brand"],
                        "Sentence": sentence,
                        "Sentiment Score": round(score, 4),
                        "Sentiment": sentiment
                    })

    return pd.DataFrame(
        results,
        columns=[
            "Response ID",
            "Date",
            "Platform",
            "Prompt",
            "Brand",
            "Sentence",
            "Sentiment Score",
            "Sentiment"
        ]
    )
