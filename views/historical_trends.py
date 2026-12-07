
import pandas as pd
import plotly.express as px
import streamlit as st

from src.chart_styles import get_brand_colors, style_chart
from src.metrics import calculate_metrics
from src.source_analysis import analyse_sources


def show_historical_trends(df, brands):
    
    st.header("Historical Trends")

    st.caption(
        "Monitor brand visibility and citation "
        "performance over time."
    )

    if df.empty:

        st.info("Collect AI responses to get started.")
        return

    # Prepare dates
    trend_df = df.copy()

    trend_df["Date"] = pd.to_datetime(
        trend_df["date"],
        errors="coerce"
    ).dt.date

    trend_df = trend_df.dropna(
        subset=["Date"]
    )

    if trend_df.empty:

        st.info("No valid collection dates available.")
        return

    trend_df = trend_df.reset_index(drop=True)

    # KPI cards
    collection_days = trend_df["Date"].nunique()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Responses Collected",
        len(trend_df)
    )

    col2.metric(
        "Collection Days",
        collection_days
    )

    col3.metric(
        "First Collection",
        trend_df["Date"].min().strftime("%d %b %Y")
    )

    col4.metric(
        "Latest Collection",
        trend_df["Date"].max().strftime("%d %b %Y")
    )

    if collection_days < 2:

        st.info(
            "Only one collection date is available. "
            "Collect responses on additional dates "
            "to identify historical trends."
        )

    st.divider()

    # Calculate daily brand metrics
    daily_results = []

    for date, daily_df in trend_df.groupby("Date"):

        metrics = calculate_metrics(
            daily_df,
            brands
        )

        metrics["Date"] = date

        daily_results.append(metrics)

    history_df = pd.concat(
        daily_results,
        ignore_index=True
    )

    history_df = history_df.sort_values("Date")

    brand_colors = get_brand_colors(
        history_df["Brand"].unique().tolist()
    )

    # Brand selection
    available_brands = sorted(
        history_df["Brand"].unique().tolist()
    )

    selected_brands = st.multiselect(
        "Select brands to compare",
        available_brands,
        default=available_brands
    )

    filtered_history = history_df[
        history_df["Brand"].isin(selected_brands)
    ]

    # Brand visibility trend
    st.subheader("Brand Visibility Over Time")

    if not filtered_history.empty:

        visibility_chart = px.line(
            filtered_history,
            x="Date",
            y="Visibility (%)",
            color="Brand",
            color_discrete_map=brand_colors,
            markers=True
        )

        visibility_chart.update_yaxes(
            range=[0, 100]
        )

        visibility_chart.update_xaxes(
            type="date",
            tickformat="%d %b %Y",
            dtick=86400000
        )

        st.plotly_chart(style_chart(visibility_chart))

    else:

        st.info("Select at least one brand.")

    # Share of voice trend
    st.subheader("Share of Voice Over Time")

    if not filtered_history.empty:

        sov_chart = px.line(
            filtered_history,
            x="Date",
            y="Share of Voice (%)",
            color="Brand",
            color_discrete_map=brand_colors,
            markers=True
        )

        sov_chart.update_yaxes(
            range=[0, 100]
        )

        sov_chart.update_xaxes(
            type="date",
            tickformat="%d %b %Y",
            dtick=86400000
        )

        st.plotly_chart(style_chart(sov_chart))

    # Brand mentions trend
    st.subheader("Brand Mentions Over Time")

    if not filtered_history.empty:

        mentions_chart = px.line(
            filtered_history,
            x="Date",
            y="Total Mentions",
            color="Brand",
            color_discrete_map=brand_colors,
            markers=True
        )

        mentions_chart.update_xaxes(
            type="date",
            tickformat="%d %b %Y",
            dtick=86400000
        )

        st.plotly_chart(style_chart(mentions_chart))

    # Average position trend
    st.subheader("Average Brand Position Over Time")

    position_df = filtered_history.dropna(
        subset=["Average Position"]
    )

    if not position_df.empty:

        position_chart = px.line(
            position_df,
            x="Date",
            y="Average Position",
            color="Brand",
            color_discrete_map=brand_colors,
            markers=True
        )

        position_chart.update_yaxes(
            autorange="reversed"
        )

        position_chart.update_xaxes(
            type="date",
            tickformat="%d %b %Y",
            dtick=86400000
        )

        st.plotly_chart(style_chart(position_chart))

        st.caption(
            "Position 1 represents the first "
            "tracked brand mentioned in a response."
        )

    else:

        st.info("No brand positions available.")

    # Research activity
    st.subheader("Research Collection Activity")

    activity_df = (
        trend_df.groupby(["Date", "platform"])
        .size()
        .reset_index(name="Responses")
    )

    activity_chart = px.bar(
        activity_df,
        x="Date",
        y="Responses",
        color="platform",
        barmode="group",
        color_discrete_map={
            "ChatGPT": "#10a37f",
            "Claude": "#d97757"
        }
    )

    activity_chart.update_xaxes(
        type="date",
        tickformat="%d %b %Y",
        dtick=86400000
    )

    st.plotly_chart(style_chart(activity_chart))

    # Citation trends
    st.subheader("Source References Over Time")

    citation_df = analyse_sources(trend_df)

    if not citation_df.empty:

        citation_df["Date"] = pd.to_datetime(
            citation_df["Date"],
            errors="coerce"
        ).dt.date

        citation_history = (
            citation_df.groupby(
                ["Date", "Platform"]
            )
            .size()
            .reset_index(name="Citations")
        )

        citation_chart = px.line(
            citation_history,
            x="Date",
            y="Citations",
            color="Platform",
            markers=True,
            color_discrete_map={
                "ChatGPT": "#10a37f",
                "Claude": "#d97757"
            }
        )

        citation_chart.update_xaxes(
            type="date",
            tickformat="%d %b %Y",
            dtick=86400000
        )

        st.plotly_chart(style_chart(citation_chart))

    else:

        st.info("No citation data available.")

    # Historical performance table
    st.subheader("Historical Performance Data")

    st.dataframe(
        filtered_history,
        hide_index=True
    )

    st.download_button(
        label="Download Historical Trends Report",
        data=filtered_history.to_csv(index=False),
        file_name="geo_pulse_historical_trends.csv",
        mime="text/csv"
    )

    st.caption(
        "For meaningful comparisons, collect "
        "identical prompts at regular intervals "
        "using comparable AI search settings."
    )
