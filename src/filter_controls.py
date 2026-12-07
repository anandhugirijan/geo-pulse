
import streamlit as st

from src.filters import (
    apply_filters,
    get_available_platforms,
    get_available_prompts,
    get_date_range,
)


def show_research_filters(df, project_id):

    if df.empty:
        return df

    available_platforms = get_available_platforms(df)

    available_prompts = get_available_prompts(df)

    min_date, max_date = get_date_range(df)

    date_key = f"filter_date_{project_id}"
    platform_key = f"filter_platform_{project_id}"
    prompt_key = f"filter_prompt_{project_id}"

    metadata_key = f"filter_metadata_{project_id}"

    previous = st.session_state.get(
        metadata_key,
        {}
    )

    # Update date range when new data becomes available
    if min_date is not None:

        current_range = (min_date, max_date)

        previous_range = previous.get("date_range")

        selected_range = st.session_state.get(date_key)

        if (
            selected_range is None
            or selected_range == previous_range
        ):

            st.session_state[date_key] = current_range

        else:

            adjusted_dates = tuple(
                max(min_date, min(date, max_date))
                for date in selected_range
            )

            if adjusted_dates != selected_range:

                st.session_state[date_key] = adjusted_dates

    # Automatically update unrestricted selections
    def update_selection(key, available, previous_options):

        selected = st.session_state.get(key)

        if (
            selected is None
            or set(selected) == set(previous_options)
        ):

            updated = available.copy()

        else:

            updated = [
                item
                for item in selected
                if item in available
            ]

        if selected != updated:

            st.session_state[key] = updated

    update_selection(
        platform_key,
        available_platforms,
        previous.get("platforms", [])
    )

    update_selection(
        prompt_key,
        available_prompts,
        previous.get("prompts", [])
    )

    # Store available options for the next rerun
    st.session_state[metadata_key] = {
        "date_range": (min_date, max_date),
        "platforms": available_platforms.copy(),
        "prompts": available_prompts.copy()
    }

    # Reset all filters
    def reset_filters():

        if min_date is not None:

            st.session_state[date_key] = (
                min_date,
                max_date
            )

        st.session_state[platform_key] = (
            available_platforms.copy()
        )

        st.session_state[prompt_key] = (
            available_prompts.copy()
        )

    with st.sidebar.expander(
        "Research Filters",
        expanded=True
    ):

        st.button(
            "Reset Filters",
            key=f"reset_filters_{project_id}",
            on_click=reset_filters
        )

        start_date = None
        end_date = None

        if min_date is not None:

            selected_dates = st.date_input(
                "Date Range",
                min_value=min_date,
                max_value=max_date,
                key=date_key
            )

            if len(selected_dates) == 2:

                start_date, end_date = selected_dates

            elif len(selected_dates) == 1:

                st.caption("Select an end date.")

        selected_platforms = st.multiselect(
            "AI Platforms",
            options=available_platforms,
            key=platform_key
        )

        selected_prompts = st.multiselect(
            "Research Prompts",
            options=available_prompts,
            key=prompt_key
        )

        filtered_df = apply_filters(
            df,
            start_date=start_date,
            end_date=end_date,
            platforms=selected_platforms,
            prompts=selected_prompts
        )

        st.caption(
            f"Showing {len(filtered_df)} of "
            f"{len(df)} responses"
        )

    return filtered_df
