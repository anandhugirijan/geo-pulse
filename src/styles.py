
import streamlit as st


def apply_custom_styles():

    st.markdown(
        """
        <style>

        /* Main dashboard spacing */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            padding-left: 3rem;
            padding-right: 3rem;
            max-width: 1600px;
        }

        /* KPI cards */
        div[data-testid="stMetric"] {
            background-color: #1E293B;
            border: 1px solid #334155;
            border-radius: 12px;
            padding: 20px;
        }

        /* KPI labels */
        div[data-testid="stMetricLabel"] {
            color: #94A3B8;
            font-weight: 500;
        }

        /* KPI values */
        div[data-testid="stMetricValue"] {
            color: #F1F5F9;
            font-weight: 700;
        }

        /* Main headings */
        h1 {
            font-weight: 800 !important;
            letter-spacing: -1px;
        }

        /* Section headings */
        h2, h3 {
            font-weight: 600 !important;
            letter-spacing: -0.5px;
        }

        /* Sidebar border */
        section[data-testid="stSidebar"] {
            border-right: 1px solid #334155;
        }

        /* Sidebar metrics */
        section[data-testid="stSidebar"]
        div[data-testid="stMetric"] {
            background-color: #0F172A;
            border: 1px solid #334155;
            padding: 15px;
        }

        /* Buttons */
        div.stButton > button,
        div.stDownloadButton > button {
            border-radius: 8px;
            font-weight: 500;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
