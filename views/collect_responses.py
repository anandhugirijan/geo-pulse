
from datetime import datetime

import pandas as pd
import streamlit as st

from src.prompt_manager import load_prompts


def show_collect_responses(data_file):

    st.header("Collect AI Responses")

    st.caption(
        "Collect and manage AI-generated responses "
        "for your GEO research."
    )

    
    # Load saved prompts for the active project
    project_folder = data_file.parent

    saved_prompts = load_prompts(project_folder)

    prompt_options = [
        item["prompt"]
        for item in saved_prompts
    ]

    prompt_source = st.radio(
        "Prompt Source",
        ["Saved Prompt", "Manual Entry"]
        if prompt_options else ["Manual Entry"],
        horizontal=True,
        key=f"prompt_source_{project_folder.name}"
    )

    with st.form(
        f"collection_page_form_{project_folder.name}"
    ):


        platform = st.selectbox(
            "AI Platform",
            ["ChatGPT", "Claude"]
        )

       
        if prompt_source == "Saved Prompt":

            prompt = st.selectbox(
                "Select Research Prompt",
                prompt_options,
                key=f"saved_prompt_{project_folder.name}"
            )

        else:

            prompt = st.text_input(
                "Search Prompt",
                placeholder="Enter your research prompt",
                key=f"manual_prompt_{project_folder.name}"
            )

        response = st.text_area(
            "AI Response",
            height=250,
            placeholder="Paste the complete AI response"
        )

        sources = st.text_area(
            "Cited Source URLs",
            height=100,
            placeholder="Paste one URL per line"
        )

        submitted = st.form_submit_button(
            "Save Response"
        )

    if submitted:

        if not prompt.strip() or not response.strip():

            st.warning(
                "Please enter a prompt and response."
            )

        else:

            new_data = pd.DataFrame([{
                "date": datetime.now().isoformat(
                    timespec="seconds"
                ),
                "platform": platform,
                "prompt": prompt.strip(),
                "response": response.strip(),
                "sources": sources.strip()
            }])

            new_data.to_csv(
                data_file,
                mode="a",
                header=not data_file.exists(),
                index=False,
                encoding="utf-8"
            )

            st.success("Response saved successfully!")

    st.divider()

    st.subheader("Collected Responses")

    if data_file.exists():

        df = pd.read_csv(
            data_file,
            keep_default_na=False
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Responses",
            len(df)
        )

        col2.metric(
            "AI Platforms",
            df["platform"].nunique()
        )

        col3.metric(
            "Unique Prompts",
            df["prompt"].nunique()
        )

        st.dataframe(
            df,
            hide_index=True
        )

        st.download_button(
            label="Download Research Dataset",
            data=df.to_csv(index=False),
            file_name="geo_pulse_responses.csv",
            mime="text/csv"
        )

    else:

        st.info("No responses collected yet.")
