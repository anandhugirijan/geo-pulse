
import json

import pandas as pd
import streamlit as st

from src.project_manager import create_project, get_project_paths, list_projects


def show_project_management(workspace_dir=None):

    st.header("Research Projects")

    st.caption(
        "Create and manage independent AI visibility "
        "research projects."
    )

    # Display confirmation after refreshing
    created_project = st.session_state.pop(
        "project_created_success",
        None
    )

    if created_project:

        st.success(
            f"Project '{created_project}' "
            "created successfully!"
        )

    projects = list_projects(
        workspace_dir=workspace_dir
    )

    st.metric("Total Research Projects", len(projects))

    st.divider()

    # Create a new project
    st.subheader("Create New Project")

    with st.form(
        "create_project_form",
        clear_on_submit=True
    ):

        name = st.text_input(
            "Project Name",
            placeholder="e.g. Digital Marketing Tools"
        )

        description = st.text_area(
            "Project Description",
            placeholder="Describe your research objectives..."
        )

        submitted = st.form_submit_button(
            "Create Project"
        )

    if submitted:

        try:

            project = create_project(
                name,
                description,
                workspace_dir=workspace_dir
            )

            st.session_state[
                "project_created_success"
            ] = project["name"]

            st.rerun()

        except ValueError as error:

            st.warning(str(error))

    st.divider()

    # Display existing research projects
    st.subheader("Your Research Projects")

    if not projects:

        st.info("No research projects available yet.")

        return

    for project in projects:

        paths = get_project_paths(
            project["id"],
            workspace_dir=workspace_dir
        )

        with open(
            paths["brands"],
            "r",
            encoding="utf-8"
        ) as file:

            brands = json.load(file)

        responses = pd.read_csv(
            paths["responses"],
            keep_default_na=False
        )

        with st.container(border=True):

            st.subheader(project["name"])

            st.write(
                project.get("description")
                or "No description provided."
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Tracked Brands",
                len(brands)
            )

            col2.metric(
                "Collected Responses",
                len(responses)
            )

            col3.metric(
                "AI Platforms",
                responses["platform"].nunique()
            )

            st.caption(
                "Created: "
                + project["created_at"][:10]
            )
