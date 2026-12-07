
import pandas as pd
import plotly.express as px
import streamlit as st

from src.chart_styles import style_chart
from src.metrics import calculate_metrics


def show_platform_comparison(df, brands):

    st.header("AI Platform Comparison")

    st.caption(
        "Compare brand performance across "
        "different AI search platforms."
    )

    if df.empty:

        st.info("Collect AI responses to get started.")
        return

    # Calculate metrics for each platform
    platform_results = []

    for platform in df["platform"].unique():

        platform_df = df[
            df["platform"] == platform
        ]

        metrics = calculate_metrics(
            platform_df,
            brands
        )

        metrics["Platform"] = platform

        platform_results.append(metrics)

    comparison_df = pd.concat(
        platform_results,
        ignore_index=True
    )

    # Consistent platform colours
    platform_colors = {
        "ChatGPT": "#10a37f",
        "Claude": "#d97757"
    }

    # Platform KPI cards
    st.subheader("Responses by Platform")

    platform_counts = df["platform"].value_counts()

    cols = st.columns(len(platform_counts))

    for col, (platform, count) in zip(
        cols, platform_counts.items()
    ):

        col.metric(platform, int(count))

    st.divider()

    # Brand visibility comparison
    st.subheader("Brand Visibility by Platform")

    visibility_chart = px.bar(
        comparison_df,
        x="Brand",
        y="Visibility (%)",
        color="Platform",
        barmode="group",
        text="Visibility (%)",
        color_discrete_map=platform_colors
    )

    visibility_chart.update_yaxes(
        range=[0, 100]
    )

    visibility_chart.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="auto"
    )

    st.plotly_chart(style_chart(visibility_chart))

    # Share of voice comparison
    st.subheader("Share of Voice by Platform")

    sov_chart = px.bar(
        comparison_df,
        x="Brand",
        y="Share of Voice (%)",
        color="Platform",
        barmode="group",
        text="Share of Voice (%)",
        color_discrete_map=platform_colors
    )

    sov_chart.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="auto"
    )

    st.plotly_chart(style_chart(sov_chart))

    # Total mentions comparison
    st.subheader("Brand Mentions by Platform")

    mentions_chart = px.bar(
        comparison_df,
        x="Brand",
        y="Total Mentions",
        color="Platform",
        barmode="group",
        text="Total Mentions",
        color_discrete_map=platform_colors
    )

    st.plotly_chart(style_chart(mentions_chart))

    # Average position comparison
    st.subheader("Average Position by Platform")

    position_df = comparison_df.dropna(
        subset=["Average Position"]
    )

    if not position_df.empty:

        position_chart = px.bar(
            position_df,
            x="Brand",
            y="Average Position",
            color="Platform",
            barmode="group",
            text="Average Position",
            color_discrete_map=platform_colors
        )

        st.plotly_chart(position_chart)

        st.caption(
            "Lower position indicates earlier "
            "appearance in AI responses."
        )

    else:

        st.info("No brand positions available.")

    # Detailed performance data
    st.subheader("Platform Performance Data")

    st.dataframe(
        comparison_df,
        hide_index=True
    )

    # Export report
    st.download_button(
        label="Download Platform Comparison Report",
        data=comparison_df.to_csv(index=False),
        file_name="geo_pulse_platform_comparison.csv",
        mime="text/csv"
    )

    st.caption(
        "Platform comparisons reflect the collected "
        "sample. Use identical prompts and comparable "
        "search settings for reliable comparisons."
    )
