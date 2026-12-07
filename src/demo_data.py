
import csv
import json
from datetime import datetime, timedelta

from src.project_manager import create_project, get_project_paths, list_projects

DEMO_PROJECT_ID = "geo_pulse_demo"

DEMO_PROJECT_NAME = "GEO Pulse Demo"


# Fictional demonstration brands
DEMO_BRANDS = {
    "AlphaTech": ["AlphaTech", "Alpha Phone"],
    "BetaTech": ["BetaTech", "Beta Phone"],
    "GammaTech": ["GammaTech", "Gamma Phone"],
    "NovaTech": ["NovaTech", "Nova Phone"],
    "OrionTech": ["OrionTech", "Orion Phone"]
}


# Sample research prompts
DEMO_PROMPTS = [
    "What are the best smartphone brands?",
    "Which smartphones offer the best camera quality?",
    "Which smartphone brands offer the best value?",
    "What are the most reliable smartphone brands?",
    "Which smartphones have the best battery life?",
    "Compare the leading smartphone brands."
]


# Synthetic response templates
RESPONSE_TEMPLATES = [
    (
        "{first} offers excellent performance "
        "and outstanding camera quality. "
        "{second} is a reliable alternative. "
        "{third} offers good value for money."
    ),
    (
        "{first} is a popular choice for consumers. "
        "{second} delivers impressive battery life. "
        "{third} has disappointing camera performance."
    ),
    (
        "{first} provides great value and excellent features. "
        "{second} has average performance. "
        "{third} offers a premium design."
    ),
    (
        "{first} has excellent build quality, "
        "but {second} has disappointing software support. "
        "{third} provides reliable performance."
    ),
    (
        "{first} and {second} are leading options. "
        "{first} offers impressive features. "
        "{third} is available at a lower price."
    ),
    (
        "{first} provides a fantastic user experience. "
        "{second} has poor battery performance. "
        "{third} offers good camera quality."
    )
]


# Illustrative source references
DEMO_SOURCES = [
    "https://example.com/smartphone-reviews",
    "https://example.org/technology-comparison",
    "https://example.net/buying-guide",
    "https://example.com/camera-comparison",
    "https://example.org/battery-analysis",
    "https://example.net/brand-review"
]


# Generate synthetic demonstration responses
def generate_demo_responses():

    responses = []

    brands = list(DEMO_BRANDS.keys())

    platforms = ["ChatGPT", "Claude"]

    start_date = datetime(2026, 11, 1)

    for day_index in range(5):

        collection_date = start_date + timedelta(
            days=day_index * 7
        )

        for platform_index, platform in enumerate(platforms):

            for prompt_index, prompt in enumerate(DEMO_PROMPTS):

                first_index = (
                    day_index
                    + prompt_index
                    + platform_index
                ) % len(brands)

                second_index = (
                    first_index + 1 + platform_index
                ) % len(brands)

                third_index = (
                    first_index + 3
                ) % len(brands)

                template_index = (
                    prompt_index
                    + day_index
                    + platform_index
                ) % len(RESPONSE_TEMPLATES)

                response = RESPONSE_TEMPLATES[
                    template_index
                ].format(
                    first=brands[first_index],
                    second=brands[second_index],
                    third=brands[third_index]
                )

                source_index = (
                    prompt_index + platform_index
                ) % len(DEMO_SOURCES)

                sources = "\n".join([
                    DEMO_SOURCES[source_index],
                    DEMO_SOURCES[
                        (source_index + 2)
                        % len(DEMO_SOURCES)
                    ]
                ])

                responses.append({
                    "date": collection_date.isoformat(
                        timespec="seconds"
                    ),
                    "platform": platform,
                    "prompt": prompt,
                    "response": response,
                    "sources": sources
                })

    return responses



# Create the demonstration research project
def create_demo_project(workspace_dir=None):

    existing_projects = list_projects(
        workspace_dir=workspace_dir
    )

    for project in existing_projects:

        if project["id"] == DEMO_PROJECT_ID:

            return project

    project = create_project(
        DEMO_PROJECT_NAME,
        (
            "Synthetic demonstration dataset for exploring "
            "GEO Pulse. All brands, responses and citations "
            "are illustrative and do not represent actual "
            "AI-generated research results."
        ),
        workspace_dir=workspace_dir
    )

    paths = get_project_paths(
        project["id"],
        workspace_dir=workspace_dir
    )

    # Save demonstration brands
    with open(
        paths["brands"],
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            DEMO_BRANDS,
            file,
            indent=4
        )

    # Generate and save demonstration responses
    responses = generate_demo_responses()

    with open(
        paths["responses"],
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "date",
                "platform",
                "prompt",
                "response",
                "sources"
            ]
        )

        writer.writeheader()

        writer.writerows(responses)

    return project