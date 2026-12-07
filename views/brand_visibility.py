
import plotly.express as px
import streamlit as st

from src.chart_styles import get_brand_colors, style_chart
from src.metrics import calculate_metrics


def show_brand_visibility(df, brands):
    
    st.header("Brand Visibility")

    st.caption(
        "Measure how frequently brands appear "
        "in AI-generated responses."
    )

    if df.empty:

        st.info("Collect AI responses to get started.")
        return

    # Calculate brand performance
    metrics_df = calculate_metrics(df, brands)

    brand_colors = get_brand_colors(
        metrics_df["Brand"].tolist()
    )

    metrics_df = metrics_df.sort_values(
        "Visibility (%)",
        ascending=False
    )

    # Identify leading brands
    visibility_leader = metrics_df.loc[
        metrics_df["Visibility (%)"].idxmax()
    ]

    sov_leader = metrics_df.loc[
        metrics_df["Share of Voice (%)"].idxmax()
    ]

    total_mentions = int(
        metrics_df["Total Mentions"].sum()
    )

    # KPI cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Responses Analysed",
        len(df)
    )

    col2.metric(
        "Total Brand Mentions",
        total_mentions
    )

    col3.metric(
        "Highest Visibility",
        f"{visibility_leader['Visibility (%)']:.1f}%"
    )

    col4.metric(
        "Share of Voice Leader",
        sov_leader["Brand"]
        if total_mentions > 0 else "N/A"
    )

    st.divider()

    # Brand visibility chart
    st.subheader("Brand Visibility Comparison")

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

    # Side-by-side charts
    left, right = st.columns(2)

    with left:

        st.subheader("Share of Voice")

        if total_mentions > 0:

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

            st.info("No brand mentions detected.")

    with right:

        st.subheader("Total Brand Mentions")

        mentions_chart = px.bar(
            metrics_df,
            x="Brand",
            y="Total Mentions",
            color="Brand",
            color_discrete_map=brand_colors,
            text="Total Mentions"
        )

        mentions_chart.update_layout(
            showlegend=False
        )

        mentions_chart = style_chart(mentions_chart)

        st.plotly_chart(mentions_chart)

    # Average position
    st.subheader("Average Brand Position")

    position_df = metrics_df.dropna(
        subset=["Average Position"]
    )

    if not position_df.empty:

        position_chart = px.bar(
            position_df.sort_values(
                "Average Position"
            ),
            x="Brand",
            y="Average Position",
            color="Brand",
            color_discrete_map=brand_colors,
            text="Average Position"
        )

        position_chart.update_layout(
            showlegend=False
        )

        position_chart = style_chart(position_chart)

        st.plotly_chart(position_chart)

        st.caption(
            "A lower position means a brand "
            "appears earlier in AI responses."
        )

    else:

        st.info("No brand positions available.")

    # Performance table
    st.subheader("Detailed Brand Performance")

    st.dataframe(
        metrics_df,
        hide_index=True
    )

    # Export report
    st.download_button(
        label="Download Brand Visibility Report",
        data=metrics_df.to_csv(index=False),
        file_name="geo_pulse_brand_visibility.csv",
        mime="text/csv"
    )

    st.caption(
        "Visibility and share of voice are based "
        "on the collected responses and tracked brands."
    )
