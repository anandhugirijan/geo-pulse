
import pandas as pd


# Apply research filters
def apply_filters(
    df,
    start_date=None,
    end_date=None,
    platforms=None,
    prompts=None
):

    filtered_df = df.copy()

    if filtered_df.empty:
        return filtered_df

    # Convert dates for filtering
    response_dates = pd.to_datetime(
        filtered_df["date"],
        errors="coerce"
    ).dt.date

    # Start date filter
    if start_date is not None:

        start_date = pd.Timestamp(start_date).date()

        filtered_df = filtered_df[
            response_dates >= start_date
        ]

    # End date filter
    if end_date is not None:

        end_date = pd.Timestamp(end_date).date()

        filtered_df = filtered_df[
            response_dates.loc[filtered_df.index] <= end_date
        ]

    # AI platform filter
    if platforms is not None:

        filtered_df = filtered_df[
            filtered_df["platform"].isin(platforms)
        ]

    # Research prompt filter
    if prompts is not None:

        filtered_df = filtered_df[
            filtered_df["prompt"].isin(prompts)
        ]

    return filtered_df


# Get available AI platforms
def get_available_platforms(df):

    if df.empty:
        return []

    return sorted(
        df["platform"].dropna().unique().tolist()
    )


# Get available research prompts
def get_available_prompts(df):

    if df.empty:
        return []

    return sorted(
        df["prompt"].dropna().unique().tolist()
    )


# Get the available date range
def get_date_range(df):

    if df.empty:
        return None, None

    dates = pd.to_datetime(
        df["date"],
        errors="coerce"
    ).dropna()

    if dates.empty:
        return None, None

    return dates.min().date(), dates.max().date()
