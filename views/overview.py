
import plotly.express as px
import streamlit as st

from src.chart_styles import get_brand_colors, style_chart
from src.metrics import calculate_metrics
from src.source_analysis import analyse_sources


def show_overview(df, brands):

    st.header("Overview")

    st.caption(
        "Monitor your brand's performance "
        "across AI search platforms."
    )

    if df.empty:

        st.info("Collect AI responses to get started.")
        return

    # Calculate marketing metrics
    metrics_df = calculate_metrics(df, brands)

    brand_colors = get_brand_colors(
        metrics_df["Brand"].tolist()
    )

    sources_df = analyse_sources(df)

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("AI Responses", len(df))

    col2.metric("Tracked Brands", len(brands))

    col3.metric("Source References", len(sources_df))

    col4.metric(
        "Unique Domains",
        sources_df["Domain"].nunique()
    )

    st.divider()

    # Create two dashboard columns
    left, right = st.columns(2)

    with left:

        st.subheader("Brand Visibility")

        visibility_chart = px.bar(
            metrics_df,
            x="Visibility (%)",
            y="Brand",
            orientation="h",
            color="Brand",
            color_discrete_map=brand_colors,
            text="Visibility (%)"
        )

        visibility_chart.update_layout(
            showlegend=False,
            yaxis={
                "categoryorder": "total ascending"
            }
        )

        visibility_chart.update_xaxes(
            range=[0, 100]
        )

        visibility_chart.update_traces(
            texttemplate="%{text:.1f}%"
        )

        visibility_chart = style_chart(visibility_chart)

        st.plotly_chart(visibility_chart)

    with right:

        st.subheader("AI Share of Voice")

        if metrics_df["Total Mentions"].sum() > 0:

            sov_chart = px.pie(
                metrics_df,
                names="Brand",
                values="Total Mentions",
                color="Brand",
                color_discrete_map=brand_colors,
                hole=0.6
            )

            sov_chart = style_chart(sov_chart)

            st.plotly_chart(sov_chart)

        else:

            st.info("No tracked brands detected.")

    st.divider()

    # Brand performance table
    st.subheader("Brand Performance Overview")

    st.dataframe(
        metrics_df.sort_values(
            "Share of Voice (%)",
            ascending=False
        ),
        hide_index=True
    )

    # Top cited websites
    st.subheader("Top Cited Websites")

    if not sources_df.empty:

        domain_counts = (
            sources_df["Domain"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        domain_counts.columns = [
            "Domain",
            "Citations"
        ]

        source_chart = px.bar(
            domain_counts,
            x="Citations",
            y="Domain",
            orientation="h",
            text="Citations",
            color_discrete_sequence=["#14B8A6"]
        )

        source_chart.update_layout(
            yaxis={
                "categoryorder": "total ascending"
            }
        )

        source_chart = style_chart(source_chart)

        st.plotly_chart(source_chart)

    else:

        st.info("No citations collected yet.")

    st.caption(
        "Results reflect the collected sample "
        "and configured brands only."
    )
