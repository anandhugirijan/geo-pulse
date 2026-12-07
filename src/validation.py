
import streamlit as st


def validate_analytics_data(
    raw_df,
    filtered_df,
    brands,
    require_brands=True
):

    if raw_df.empty:

        st.info(
            "No AI responses have been collected "
            "for this project yet. Visit Collect "
            "Responses to get started."
        )

        return False

    if filtered_df.empty:

        st.warning(
            "No responses match your current filters. "
            "Adjust or reset your Research Filters."
        )

        return False

    if require_brands and not brands:

        st.info(
            "No brands have been configured for "
            "this project. Visit Brand Settings "
            "to add your tracked brands."
        )

        return False

    return True
