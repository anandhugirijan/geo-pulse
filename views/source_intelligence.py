
import plotly.express as px
import streamlit as st

from src.chart_styles import style_chart
from src.source_analysis import analyse_sources


def show_source_intelligence(df):

    st.header("Source & Citation Intelligence")

    st.caption(
        "Discover which websites and publishers "
        "are referenced by AI search platforms."
    )

    if df.empty:

        st.info("Collect AI responses to get started.")
        return

    sources_df = analyse_sources(df)

    if sources_df.empty:

        st.info("No source URLs have been collected.")
        return

    # Calculate citation metrics
    total_citations = len(sources_df)

    unique_domains = sources_df["Domain"].nunique()

    cited_responses = sources_df[
        "Response ID"
    ].nunique()

    citation_rate = (
        cited_responses / len(df) * 100
    )

    # Count citations by domain
    domain_counts = (
        sources_df["Domain"]
        .value_counts()
        .reset_index()
    )

    domain_counts.columns = [
        "Domain",
        "Citations"
    ]

    most_cited = domain_counts.iloc[0]["Domain"]

    # Calculate citation share
    domain_counts["Citation Share (%)"] = (
        domain_counts["Citations"]
        / total_citations * 100
    ).round(2)

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Source References",
        total_citations
    )

    col2.metric(
        "Unique Domains",
        unique_domains
    )

    col3.metric(
        "Most Cited Domain",
        most_cited
    )

    col4.metric(
        "Citation Rate",
        f"{citation_rate:.1f}%"
    )

    st.divider()

    # Most cited websites
    st.subheader("Most Cited Websites")

    top_domains = domain_counts.head(15)

    
    domain_chart = px.bar(
        top_domains,
        x="Citations",
        y="Domain",
        orientation="h",
        text="Citations",
        color_discrete_sequence=["#14B8A6"]
    )

    domain_chart.update_layout(
        yaxis={
            "categoryorder": "total ascending"
        },
        coloraxis_showscale=False
    )

    st.plotly_chart(style_chart(domain_chart))

    # Platform colours
    platform_colors = {
        "ChatGPT": "#10a37f",
        "Claude": "#d97757"
    }

    # Citations by platform
    st.subheader("Citations by AI Platform")

    platform_sources = (
        sources_df.groupby(
            ["Platform", "Domain"]
        )
        .size()
        .reset_index(name="Citations")
    )

    platform_chart = px.bar(
        platform_sources,
        x="Domain",
        y="Citations",
        color="Platform",
        barmode="group",
        text="Citations",
        color_discrete_map=platform_colors
    )

    st.plotly_chart(style_chart(platform_chart))

    # Citation share
    st.subheader("Publisher Citation Share")

    share_chart = px.pie(
        domain_counts,
        names="Domain",
        values="Citations",
        hole=0.6
    )

    st.plotly_chart(style_chart(share_chart))

    # Cross-platform source overlap
    st.subheader("Cross-Platform Source Overlap")

    overlap_df = (
        sources_df.groupby("Domain")[
            "Platform"
        ]
        .nunique()
        .reset_index(name="Platforms")
    )

    shared_domains = overlap_df[
        overlap_df["Platforms"] > 1
    ]

    st.metric(
        "Shared Domains",
        len(shared_domains)
    )

    if not shared_domains.empty:

        st.dataframe(
            shared_domains,
            hide_index=True
        )

    else:

        st.info(
            "No shared domains detected "
            "across AI platforms."
        )

    # Publisher performance table
    st.subheader("Publisher Performance")

    st.dataframe(
        domain_counts,
        hide_index=True
    )

    # Detailed citation data
    st.subheader("Detailed Citation Data")

    st.dataframe(
        sources_df,
        hide_index=True
    )

    # Download reports
    left, right = st.columns(2)

    with left:

        st.download_button(
            label="Download Citation Report",
            data=sources_df.to_csv(index=False),
            file_name="geo_pulse_citations.csv",
            mime="text/csv"
        )

    with right:

        st.download_button(
            label="Download Publisher Report",
            data=domain_counts.to_csv(index=False),
            file_name="geo_pulse_publishers.csv",
            mime="text/csv"
        )

    st.caption(
        "Citation analysis is based on recorded "
        "source URLs. Citations do not establish "
        "which sources caused a brand recommendation."
    )