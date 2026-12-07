
import json
from datetime import datetime
from pathlib import Path
from uuid import uuid4

# Available prompt categories
PROMPT_CATEGORIES = [
    "Brand Discovery",
    "Competitor Comparison",
    "Product Recommendation",
    "Purchase Intent",
    "Informational",
    "Brand Reputation",
    "Other"
]


# Locate the project's prompt library
def get_prompts_file(project_folder):

    return Path(project_folder) / "prompts.json"


# Load saved prompts
def load_prompts(project_folder):

    prompts_file = get_prompts_file(project_folder)

    if not prompts_file.exists():
        return []

    with open(
        prompts_file,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


# Save the prompt library
def save_prompts(project_folder, prompts):

    prompts_file = get_prompts_file(project_folder)

    with open(
        prompts_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            prompts,
            file,
            indent=4,
            ensure_ascii=False
        )


# Add a new research prompt
def add_prompt(project_folder, prompt, category, notes=""):

    prompt = prompt.strip()

    if not prompt:
        raise ValueError("Prompt cannot be empty.")

    if category not in PROMPT_CATEGORIES:
        raise ValueError("Invalid prompt category.")

    prompts = load_prompts(project_folder)

    for existing in prompts:

        if existing["prompt"].casefold() == prompt.casefold():
            raise ValueError("This prompt already exists.")

    new_prompt = {
        "id": str(uuid4()),
        "prompt": prompt,
        "category": category,
        "notes": notes.strip(),
        "created_at": datetime.now().isoformat(
            timespec="seconds"
        )
    }

    prompts.append(new_prompt)

    save_prompts(project_folder, prompts)

    return new_prompt


# Delete a saved prompt
def delete_prompt(project_folder, prompt_id):

    prompts = load_prompts(project_folder)

    updated_prompts = [
        prompt
        for prompt in prompts
        if prompt["id"] != prompt_id
    ]

    if len(updated_prompts) == len(prompts):
        return False

    save_prompts(project_folder, updated_prompts)

    return True
