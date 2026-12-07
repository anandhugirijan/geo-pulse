
import pandas as pd
import streamlit as st

from src.brand_analysis import load_brands
from src.demo_data import create_demo_project
from src.filter_controls import show_research_filters
from src.project_manager import get_project_paths, list_projects
from src.styles import apply_custom_styles
from src.validation import validate_analytics_data
from src.workspace_manager import get_workspace_dir, get_workspace_mode, is_demo_mode
from views.brand_settings import show_brand_settings
from views.brand_visibility import show_brand_visibility
from views.collect_responses import show_collect_responses
from views.historical_trends import show_historical_trends
from views.overview import show_overview
from views.platform_comparison import show_platform_comparison
from views.project_management import show_project_management
from views.prompt_library import show_prompt_library
from views.sentiment import show_sentiment
from views.source_intelligence import show_source_intelligence

# Configure the website
st.set_page_config(
    page_title="GEO Pulse",
    page_icon="📊",
    layout="wide"
)

# Apply custom dashboard styling
apply_custom_styles()

# Dashboard navigation
st.sidebar.title("GEO Pulse")
# Initialize the active research workspace
workspace_dir = get_workspace_dir()

st.sidebar.caption(
    f"Operating Mode: {get_workspace_mode()}"
)

if is_demo_mode():

    st.sidebar.info(
        "Temporary demo workspace. "
        "Data may be lost when your session ends."
    )

# Active research project
available_projects = list_projects(
    workspace_dir=workspace_dir
)


# First-time setup
if not available_projects:

    st.title("Welcome to GEO Pulse")

    st.markdown(
        "### AI Search Visibility & GEO Intelligence"
    )

    st.write(
        "Monitor brand visibility, competitor performance, "
        "sentiment and source citations across AI search "
        "platforms."
    )

    st.sidebar.info("First-time setup")

    st.subheader("Explore GEO Pulse")

    st.write(
        "Discover the dashboard using a preloaded "
        "demonstration research project."
    )

    st.caption(
        "60 synthetic responses, 5 fictional brands, "
        "2 AI platforms and 5 collection dates."
    )

   
    if st.button(
        "Explore Demo Project",
        type="primary"
    ):

        create_demo_project(
            workspace_dir=workspace_dir
        )

        st.rerun()


    st.divider()

    st.info(
        "Alternatively, create your own research project "
        "to start collecting and analysing AI responses."
    )

    show_project_management(
    workspace_dir=workspace_dir
)

    st.stop()


project_options = {
    project["id"]: project["name"]
    for project in available_projects
}

active_project_id = st.sidebar.selectbox(
    "Active Project",
    options=list(project_options.keys()),
    format_func=lambda project_id: project_options[project_id],
    key="active_project"
)

active_project_paths = get_project_paths(
    active_project_id,
    workspace_dir=workspace_dir
)

# Use the selected project's response dataset
DATA_FILE = active_project_paths["responses"]

# Load the selected project's brand configuration
brands = load_brands(
    active_project_paths["brands"]
)
if active_project_id == "geo_pulse_demo":

    st.info(
        "Demonstration project: All responses, brands "
        "and citations are synthetic and provided "
        "for illustrative purposes only."
    )

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Research Projects",
        "Prompt Library",
        "Collect Responses",
        "Brand Visibility",
        "Platform Comparison",
        "Source Intelligence",
        "Sentiment Analysis",
        "Historical Trends",
        "Brand Settings"
    ]
)

# Load the active project's research data
if DATA_FILE.exists():

    raw_df = pd.read_csv(
        DATA_FILE,
        keep_default_na=False
    )

else:

    raw_df = pd.DataFrame(
        columns=[
            "date",
            "platform",
            "prompt",
            "response",
            "sources"
        ]
    )

# Apply global research filters
filtered_df = show_research_filters(
    raw_df,
    active_project_id
)

st.sidebar.divider()

# Sidebar project summary
st.sidebar.header("Research Summary")

st.sidebar.metric(
    "Tracked Brands",
    len(brands)
)

st.sidebar.metric(
    "Collected Responses",
    len(raw_df)
)

st.sidebar.divider()

st.sidebar.caption("GEO Pulse | Version 0.1")

st.sidebar.caption("AI Search Visibility Tracker")

# Validate analytics data before displaying pages
analytics_pages = [
    "Overview",
    "Brand Visibility",
    "Platform Comparison",
    "Source Intelligence",
    "Sentiment Analysis",
    "Historical Trends"
]


if page in analytics_pages and not validate_analytics_data(
    raw_df,
    filtered_df,
    brands,
    require_brands=(page != "Source Intelligence")
):

    st.stop()


# Display the Overview page
if page == "Overview":

    st.title("GEO Pulse")

    show_overview(
        filtered_df.copy(),
        brands
    )

    st.stop()

# Display the data collection page
if page == "Collect Responses":

    st.title("GEO Pulse")

    show_collect_responses(DATA_FILE)

    st.stop()

# Display the Brand Visibility page
if page == "Brand Visibility":

    st.title("GEO Pulse")

    show_brand_visibility(
        filtered_df.copy(),
        brands
    )

    st.stop()

# Display the Platform Comparison page
if page == "Platform Comparison":

    st.title("GEO Pulse")

    show_platform_comparison(
        filtered_df.copy(),
        brands
    )

    st.stop()

# Display the Source Intelligence page
if page == "Source Intelligence":

    st.title("GEO Pulse")

    show_source_intelligence(filtered_df.copy())

    st.stop()

# Display the Sentiment Analysis page
if page == "Sentiment Analysis":

    st.title("GEO Pulse")

    show_sentiment(
        filtered_df.copy(),
        brands
    )

    st.stop()

# Display the Historical Trends page
if page == "Historical Trends":

    st.title("GEO Pulse")

    show_historical_trends(
        filtered_df.copy(),
        brands
    )

    st.stop()

# Display the Brand Settings page
if page == "Brand Settings":

    st.title("GEO Pulse")

    show_brand_settings(active_project_paths["brands"])

    st.stop()

# Display the Research Projects page
if page == "Research Projects":

    st.title("GEO Pulse")

    show_project_management(
    workspace_dir=workspace_dir
)

    st.stop()

# Display the Prompt Library page
if page == "Prompt Library":

    st.title("GEO Pulse")

    show_prompt_library(
        active_project_paths["folder"]
    )

    st.stop()
