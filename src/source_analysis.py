
import re
from urllib.parse import urlparse

import pandas as pd


# Extract URLs from the saved source text
def extract_urls(text):

    pattern = r"https?://[^\s<>\"')\]]+"

    urls = re.findall(pattern, str(text))

    urls = [
        url.rstrip(".,;")
        for url in urls
    ]

    return list(dict.fromkeys(urls))


# Extract the domain from a URL
def extract_domain(url):

    domain = urlparse(url).hostname or ""

    domain = domain.lower()

    domain = domain.removeprefix("www.")

    return domain


# Analyse sources from all collected responses
def analyse_sources(df):

    results = []

    for index, row in df.iterrows():

        urls = extract_urls(row["sources"])

        for url in urls:

            domain = extract_domain(url)

            if domain:

                results.append({
                    "Response ID": index,
                    "Date": row["date"],
                    "Platform": row["platform"],
                    "Prompt": row["prompt"],
                    "URL": url,
                    "Domain": domain
                })

    return pd.DataFrame(
        results,
        columns=[
            "Response ID",
            "Date",
            "Platform",
            "Prompt",
            "URL",
            "Domain"
        ]
    )
