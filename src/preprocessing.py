"""Preprocessing helpers used in the analysis notebooks."""

import pandas as pd


BMI_BINS = [0, 18.5, 25, 30, float("inf")]
BMI_LABELS = ["저체중", "정상", "과체중", "비만"]

AGE_BINS = [0, 40, 60, 65, float("inf")]
AGE_LABELS = ["청년층", "중장년층", "준고령층", "노년층"]


def add_binned_column(df, target_col, bins, labels, new_col_name, right=False):
    """Add a categorical column by binning a numeric column."""
    result = df.copy()
    result[new_col_name] = pd.cut(
        result[target_col],
        bins=bins,
        labels=labels,
        right=right,
    )
    return result


def add_health_categories(df):
    """Add BMI and age group columns used throughout the analysis."""
    result = add_binned_column(
        df,
        target_col="BMI",
        bins=BMI_BINS,
        labels=BMI_LABELS,
        new_col_name="체중 상태 구분",
    )
    result = add_binned_column(
        result,
        target_col="나이",
        bins=AGE_BINS,
        labels=AGE_LABELS,
        new_col_name="연령대",
    )
    return result


def add_smoking_label(df):
    """Add a readable smoking status column from the binary label column."""
    result = df.copy()
    result["흡연여부"] = result["label"].map({0: "비흡연자", 1: "흡연자"})
    return result


def prepare_analysis_data(df):
    """Apply the common preprocessing steps for exploratory analysis."""
    result = add_health_categories(df)
    result = add_smoking_label(result)
    return result
