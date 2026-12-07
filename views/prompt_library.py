
import streamlit as st

from src.prompt_manager import (
    PROMPT_CATEGORIES,
    add_prompt,
    delete_prompt,
    load_prompts,
)


def show_prompt_library(project_folder):

    st.header("Prompt Library")

    st.caption(
        "Save, organise and reuse your AI visibility "
        "research prompts."
    )

    project_key = project_folder.name

    prompts = load_prompts(project_folder)

    # Summary metrics
    col1, col2 = st.columns(2)

    col1.metric("Saved Prompts", len(prompts))

    col2.metric(
        "Categories",
        len({p["category"] for p in prompts})
    )

    st.divider()

    # Add a new prompt
    st.subheader("Add Research Prompt")

    with st.form(
        f"add_prompt_form_{project_key}",
        clear_on_submit=True
    ):

        prompt = st.text_area(
            "Research Prompt",
            placeholder="Enter your research question..."
        )

        category = st.selectbox(
            "Prompt Category",
            PROMPT_CATEGORIES
        )

        notes = st.text_area(
            "Research Notes (Optional)",
            placeholder="Add context or research objectives..."
        )

        submitted = st.form_submit_button(
            "Save Prompt"
        )

    if submitted:

        try:

            add_prompt(
                project_folder,
                prompt,
                category,
                notes
            )

            st.success("Research prompt saved successfully!")

            st.rerun()

        except ValueError as error:

            st.warning(str(error))

    st.divider()

    # Saved prompt library
    st.subheader("Your Saved Prompts")

    if not prompts:

        st.info("No research prompts saved yet.")

        return

    selected_category = st.selectbox(
        "Filter by Category",
        ["All Categories"] + PROMPT_CATEGORIES,
        key=f"prompt_filter_{project_key}"
    )

    filtered_prompts = [
        p for p in prompts
        if selected_category == "All Categories"
        or p["category"] == selected_category
    ]

    st.caption(
        f"Showing {len(filtered_prompts)} of "
        f"{len(prompts)} saved prompts"
    )

    for item in filtered_prompts:

        with st.container(border=True):

            st.caption(item["category"])

            st.markdown("**Research Prompt**")

            st.code(
                item["prompt"],
                language=None,
                wrap_lines=True
            )

            if item.get("notes"):

                st.write(item["notes"])

            st.caption(
                "Created: " + item["created_at"][:10]
            )

            confirm_delete = st.checkbox(
                "Confirm deletion",
                key=f"confirm_{project_key}_{item['id']}"
            )

            if st.button(
                "Delete Prompt",
                key=f"delete_{project_key}_{item['id']}",
                disabled=not confirm_delete
            ):

                delete_prompt(
                    project_folder,
                    item["id"]
                )

                st.rerun()
