
import json

import pandas as pd
import streamlit as st

from src.brand_analysis import load_brands


def show_brand_settings(brands_file):

    # Load the active project's brand configuration
    brands = load_brands(brands_file)

    st.header("Brand Tracking Settings")

    st.caption(
        "Manage the brands, competitors and "
        "keywords you want GEO Pulse to monitor."
    )

    # Current brand statistics
    col1, col2 = st.columns(2)

    col1.metric(
        "Tracked Brands",
        len(brands)
    )

    col2.metric(
        "Tracked Keywords",
        sum(len(aliases) for aliases in brands.values())
    )

    st.divider()

    st.subheader("Manage Tracked Brands")

    st.write(
        "Add, edit or remove brands using "
        "the table below."
    )

    st.info(
        "Separate alternative brand names "
        "and product names with commas."
    )

    # Prepare existing brand configuration
    brand_df = pd.DataFrame(
        [
            {
                "Brand": brand,
                "Aliases": ", ".join(aliases)
            }
            for brand, aliases in brands.items()
        ],
        columns=["Brand", "Aliases"]
    )

    # Editable brand table
    with st.form(
        f"dedicated_brand_settings_form_{brands_file.parent.name}"
    ):

        edited_df = st.data_editor(
            brand_df,
            num_rows="dynamic",
            hide_index=True,
            key=f"dedicated_brand_editor_{brands_file.parent.name}",
            column_config={
                "Brand": st.column_config.TextColumn(
                    "Brand Name",
                    required=True
                ),
                "Aliases": st.column_config.TextColumn(
                    "Aliases and Keywords",
                    width="large"
                )
            }
        )

        save_settings = st.form_submit_button(
            "Save Brand Settings"
        )

    if save_settings:

        updated_brands = {}
        seen_brands = set()
        duplicate_brands = []

        for _, row in edited_df.iterrows():

            if pd.isna(row["Brand"]):
                continue

            brand = str(row["Brand"]).strip()

            if not brand:
                continue

            if brand.casefold() in seen_brands:

                duplicate_brands.append(brand)
                continue

            seen_brands.add(brand.casefold())

            aliases_text = (
                ""
                if pd.isna(row["Aliases"])
                else str(row["Aliases"])
            )

            aliases = [
                alias.strip()
                for alias in aliases_text.split(",")
                if alias.strip()
            ]

            # Include the main brand name
            unique_aliases = []
            seen_aliases = set()

            for alias in [brand] + aliases:

                if alias.casefold() not in seen_aliases:

                    unique_aliases.append(alias)
                    seen_aliases.add(alias.casefold())

            updated_brands[brand] = unique_aliases

        if duplicate_brands:

            st.error(
                "Duplicate brand names detected: "
                + ", ".join(duplicate_brands)
            )

        elif not updated_brands:

            st.warning(
                "Please keep at least one tracked brand."
            )

        else:

            with open(
                brands_file,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    updated_brands,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            st.session_state[
                f"brand_settings_saved_{brands_file.parent.name}"
            ] = True

            st.rerun()

    if st.session_state.pop(
        f"brand_settings_saved_{brands_file.parent.name}",
        False
    ):

        st.success(
            "Brand tracking settings saved successfully!"
        )

    st.divider()

    # Explain how brand tracking works
    st.subheader("How Brand Tracking Works")

    st.markdown(
        """
        **Brand Name:** The primary name displayed
        throughout the dashboard.

        **Aliases:** Alternative names, product names
        or keywords associated with the brand.

        **Example:** Apple can include iPhone,
        Apple iPhone and Apple as tracked keywords.
        """
    )

    st.warning(
        "Avoid generic or overlapping keywords, "
        "as they may produce inaccurate brand mentions."
    )

    # Display current configuration
    st.subheader("Current Brand Configuration")

    for brand, aliases in brands.items():

        with st.expander(brand):

            st.write(", ".join(aliases))

    # Download settings
    st.download_button(
        label="Download Brand Configuration",
        data=json.dumps(
            brands,
            indent=4,
            ensure_ascii=False
        ),
        file_name="geo_pulse_brand_settings.json",
        mime="application/json"
    )

    st.caption(
        "Changes apply to all existing and future "
        "research responses. Historical metrics are "
        "recalculated using the current configuration."
    )
