
import csv
import json
import re
from datetime import datetime
from pathlib import Path

# Locate the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

PROJECTS_DIR = BASE_DIR / "projects"


# Resolve the selected research workspace
def resolve_workspace(workspace_dir=None):

    if workspace_dir is None:

        workspace = PROJECTS_DIR

    else:

        workspace = Path(workspace_dir)

    workspace.mkdir(
        parents=True,
        exist_ok=True
    )

    return workspace


# Convert a project name into a folder ID
def generate_project_id(name):

    project_id = re.sub(
        r"[^a-z0-9]+",
        "_",
        name.lower().strip()
    ).strip("_")

    return project_id


# Create a new research project
def create_project(
    name,
    description="",
    workspace_dir=None
):

    workspace = resolve_workspace(workspace_dir)

    name = name.strip()

    if not name:
        raise ValueError("Project name cannot be empty.")

    project_id = generate_project_id(name)

    if not project_id:
        raise ValueError("Invalid project name.")

    project_folder = workspace / project_id

    if project_folder.exists():
        raise ValueError("A project with this ID already exists.")

    project_folder.mkdir()

    # Project information
    project_info = {
        "id": project_id,
        "name": name,
        "description": description,
        "created_at": datetime.now().isoformat(
            timespec="seconds"
        )
    }

    with open(
        project_folder / "project.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(project_info, file, indent=4)

    # Empty brand configuration
    with open(
        project_folder / "brands.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump({}, file, indent=4)

    # Empty response dataset
    with open(
        project_folder / "responses.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "date",
            "platform",
            "prompt",
            "response",
            "sources"
        ])

    return project_info


# List all available research projects
def list_projects(workspace_dir=None):

    workspace = resolve_workspace(workspace_dir)

    projects = []

    for folder in workspace.iterdir():

        if not folder.is_dir():
            continue

        metadata_file = folder / "project.json"

        if metadata_file.exists():

            with open(
                metadata_file,
                "r",
                encoding="utf-8"
            ) as file:

                projects.append(json.load(file))

    return sorted(
        projects,
        key=lambda project: project["name"].lower()
    )


# Locate the files for a selected project
def get_project_paths(
    project_id,
    workspace_dir=None
):

    workspace = resolve_workspace(workspace_dir)

    if not re.fullmatch(r"[a-z0-9_]+", project_id):
        raise ValueError("Invalid project ID.")

    folder = workspace / project_id

    if not folder.is_dir():
        raise ValueError("Project does not exist.")

    return {
        "folder": folder,
        "metadata": folder / "project.json",
        "brands": folder / "brands.json",
        "responses": folder / "responses.csv"
    }
