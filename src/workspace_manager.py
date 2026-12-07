
import os
import tempfile
from pathlib import Path

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent

LOCAL_PROJECTS_DIR = BASE_DIR / "projects"


# Determine the application operating mode
def is_demo_mode():

    return os.getenv(
        "GEO_PULSE_DEMO_MODE",
        "false"
    ).strip().lower() in (
        "true",
        "1",
        "yes"
    )


# Return the appropriate research workspace
def get_workspace_dir():

    # Local mode: persistent research storage
    if not is_demo_mode():

        LOCAL_PROJECTS_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        return LOCAL_PROJECTS_DIR

    # Public demo mode: independent session storage
    if "geo_pulse_workspace" not in st.session_state:

        st.session_state[
            "geo_pulse_workspace"
        ] = tempfile.TemporaryDirectory(
            prefix="geo_pulse_session_"
        )

    workspace = Path(
        st.session_state[
            "geo_pulse_workspace"
        ].name
    )

    workspace.mkdir(
        parents=True,
        exist_ok=True
    )

    return workspace


# Return a readable operating mode label
def get_workspace_mode():

    if is_demo_mode():

        return "Public Demo"

    return "Local"
