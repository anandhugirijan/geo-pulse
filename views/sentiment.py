
import pandas as pd
import plotly.express as px
import streamlit as st

from src.chart_styles import style_chart
from src.sentiment_analysis import analyse_sentiment


def show_sentiment(df, brands):

    st.header("Brand Sentiment Intelligence")

    st.caption(
        "Understand how AI search platforms "
        "describe your brand and competitors."
    )

    if df.empty:

        st.info("Collect AI responses to get started.")
        return

    sentiment_df = analyse_sentiment(df, brands)

    if sentiment_df.empty:

        st.info("No brand sentiment data available.")
        return

    # Sentiment colours
    sentiment_colors = {
        "Positive": "#22c55e",
        "Neutral": "#9ca3af",
        "Negative": "#ef4444"
    }

    # Calculate sentiment metrics
    total = len(sentiment_df)

    positive = (
        sentiment_df["Sentiment"] == "Positive"
    ).sum()

    neutral = (
        sentiment_df["Sentiment"] == "Neutral"
    ).sum()

    negative = (
        sentiment_df["Sentiment"] == "Negative"
    ).sum()

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Analysed Brand Contexts",
        total
    )

    col2.metric(
        "Positive Sentiment",
        f"{positive / total * 100:.1f}%"
    )

    col3.metric(
        "Neutral Sentiment",
        f"{neutral / total * 100:.1f}%"
    )

    col4.metric(
        "Negative Sentiment",
        f"{negative / total * 100:.1f}%"
    )

    st.divider()

    # Sentiment distribution by brand
    st.subheader("Sentiment Distribution by Brand")

    brand_sentiment = (
        sentiment_df.groupby(
            ["Brand", "Sentiment"]
        )
        .size()
        .reset_index(name="Count")
    )

    brand_sentiment["Percentage"] = (
        brand_sentiment["Count"]
        / brand_sentiment.groupby(
            "Brand"
        )["Count"].transform("sum")
        * 100
    )

    brand_chart = px.bar(
        brand_sentiment,
        x="Brand",
        y="Percentage",
        color="Sentiment",
        barmode="stack",
        text="Percentage",
        color_discrete_map=sentiment_colors
    )

    brand_chart.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="auto"
    )

    brand_chart.update_yaxes(range=[0, 100])

    st.plotly_chart(style_chart(brand_chart))

    # Side-by-side charts
    left, right = st.columns(2)

    with left:

        st.subheader("Overall Sentiment")

        sentiment_counts = pd.DataFrame({
            "Sentiment": [
                "Positive",
                "Neutral",
                "Negative"
            ],
            "Count": [
                positive,
                neutral,
                negative
            ]
        })

        pie_chart = px.pie(
            sentiment_counts,
            names="Sentiment",
            values="Count",
            color="Sentiment",
            color_discrete_map=sentiment_colors,
            hole=0.6
        )

        st.plotly_chart(style_chart(pie_chart))

    with right:

        st.subheader("Sentiment by AI Platform")

        platform_sentiment = (
            sentiment_df.groupby(
                ["Platform", "Sentiment"]
            )
            .size()
            .reset_index(name="Count")
        )

        platform_sentiment["Percentage"] = (
            platform_sentiment["Count"]
            / platform_sentiment.groupby(
                "Platform"
            )["Count"].transform("sum")
            * 100
        )

        platform_chart = px.bar(
            platform_sentiment,
            x="Platform",
            y="Percentage",
            color="Sentiment",
            barmode="stack",
            text="Percentage",
            color_discrete_map=sentiment_colors
        )

        platform_chart.update_traces(
            texttemplate="%{text:.1f}%"
        )

        platform_chart.update_yaxes(
            range=[0, 100]
        )

        st.plotly_chart(style_chart(platform_chart))

    # Average sentiment score
    st.subheader("Average Sentiment Score by Brand")

    average_sentiment = (
        sentiment_df.groupby("Brand")[
            "Sentiment Score"
        ]
        .mean()
        .reset_index()
    )

    average_chart = px.bar(
        average_sentiment,
        x="Brand",
        y="Sentiment Score",
        color="Sentiment Score",
        color_continuous_scale=[
            "red", "gray", "green"
        ],
        range_color=[-1, 1],
        text_auto=".2f"
    )

    average_chart.update_yaxes(range=[-1, 1])

    st.plotly_chart(style_chart(average_chart))

    # Explore individual brand contexts
    st.subheader("Explore Brand Sentiment")

    selected_brand = st.selectbox(
        "Select a brand",
        ["All Brands"] + sorted(
            sentiment_df["Brand"].unique().tolist()
        )
    )

    selected_sentiment = st.selectbox(
        "Select sentiment",
        [
            "All Sentiments",
            "Positive",
            "Neutral",
            "Negative"
        ]
    )

    filtered_df = sentiment_df.copy()

    if selected_brand != "All Brands":

        filtered_df = filtered_df[
            filtered_df["Brand"] == selected_brand
        ]

    if selected_sentiment != "All Sentiments":

        filtered_df = filtered_df[
            filtered_df["Sentiment"]
            == selected_sentiment
        ]

    st.metric(
        "Matching Brand Contexts",
        len(filtered_df)
    )

    st.dataframe(
        filtered_df,
        hide_index=True
    )

    # Download reports
    st.download_button(
        label="Download Full Sentiment Report",
        data=sentiment_df.to_csv(index=False),
        file_name="geo_pulse_sentiment.csv",
        mime="text/csv"
    )

    st.download_button(
        label="Download Filtered Sentiment Report",
        data=filtered_df.to_csv(index=False),
        file_name="geo_pulse_filtered_sentiment.csv",
        mime="text/csv"
    )

    st.caption(
        "Sentiment is estimated using VADER "
        "on sentences containing brand mentions. "
        "Comparative sentences and technical language "
        "may produce inaccurate classifications."
    )
