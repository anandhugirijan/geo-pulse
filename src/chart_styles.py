
import hashlib

# Brand colours
BRAND_COLORS = {
    "Apple": "#94A3B8",
    "Samsung": "#3B82F6",
    "Google Pixel": "#FBBF24",
    "Xiaomi": "#F97316",
    "OnePlus": "#EF4444",
    "Vivo": "#A78BFA"
}


# AI platform colours
PLATFORM_COLORS = {
    "ChatGPT": "#10A37F",
    "Claude": "#D97757"
}


# Sentiment colours
SENTIMENT_COLORS = {
    "Positive": "#22C55E",
    "Neutral": "#94A3B8",
    "Negative": "#EF4444"
}


# Colours for additional brands
EXTRA_COLORS = [
    "#14B8A6",
    "#EC4899",
    "#38BDF8",
    "#84CC16",
    "#F472B6",
    "#818CF8",
    "#06B6D4",
    "#E879F9"
]


def get_brand_colors(brands):

    colors = BRAND_COLORS.copy()

    for brand in brands:

        if brand not in colors:

            brand_hash = hashlib.md5(
                brand.encode("utf-8")
            ).hexdigest()

            index = (
                int(brand_hash, 16)
                % len(EXTRA_COLORS)
            )

            colors[brand] = EXTRA_COLORS[index]

    return colors


def style_chart(fig, height=380):

    
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",

        font={
            "family": "Arial",
            "color": "#F1F5F9",
            "size": 12
        },

        height=height,

        margin={
            "l": 20,
            "r": 20,
            "t": 25,
            "b": 25
        },

        legend={
            "bgcolor": "rgba(0,0,0,0)",
            "font": {
                "color": "#CBD5E1"
            }
        },

                hoverlabel={
            "bgcolor": "#1E293B",
            "font_color": "#F1F5F9"
        }
    )

    fig.update_xaxes(
        gridcolor="#334155",
        zerolinecolor="#334155"
    )

    fig.update_yaxes(
        gridcolor="#334155",
        zerolinecolor="#334155"
    )

    return fig
